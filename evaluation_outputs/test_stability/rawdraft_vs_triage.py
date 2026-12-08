"""Cross-check stage 2's labels for the raw Opus drafts against the gold set triage records.

For each gold set: the judge's labels for the raw draft (the Opus full-corpus extraction) are compared with
the findings of every gold set construction report and their Triage decisions.

- Judge-flagged gold rules: status partial or missing.
- Gold rules a fixed finding touched: a finding naming the rule (or, in atomic reports, filed under it)
  whose Triage line says fixed (also partly / differently), split by severity and category.
- New gold rules: ids not in the raw draft (added during construction).

Writes rawdraft_vs_triage.json (per gold rule) and prints a summary. Free, no model calls.
"""
import glob, json, os, re, sys, collections

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
GOLD = os.path.join(ROOT, 'gold_set')
EVAL = os.path.join(ROOT, 'evaluation_outputs', 'anthropic', 'claude-opus-5.5')

NON_MEANING = {'citation', 'citations', 'evidence', 'vagueness', 'vague terms', 'grammar', 'format',
               'note', 'notes', 'terminology', 'terminology and vocabulary', 'vocabulary', 'wording',
               'clarity', 'style'}
RID = re.compile(r'\b(?:[A-Z]{2,6}-)?[A-Z]{2,6}-\d{2}\b')


def decision(text):
    for line in text.splitlines():
        l = line.lower()
        if 'triage' in l and 'proposed triage' not in l:
            if re.search(r'not an error|rejected', l):
                return 'rejected'
            if 'ignored' in l:
                return 'ignored'
            if re.search(r'fixed|partly|applied|added|removed|merged|split|reworded', l):
                return 'fixed'
    return None


def findings(path):
    text = open(path, encoding='utf-8').read()
    sev_section, rule_section, out = None, None, []
    blocks = re.split(r'(?m)^(#{2,3} .*)$', text)
    for i in range(1, len(blocks), 2):
        head, body = blocks[i], blocks[i + 1]
        if head.startswith('## '):
            h = head[3:].strip().lower()
            if h.startswith('major'):
                sev_section = 'major'
            elif h.startswith('minor'):
                sev_section = 'minor'
            m = RID.match(head[3:].strip())
            rule_section = m.group(0) if m else None
            continue
        m = re.search(r'\*([^*]+)\*\s*·\s*(major|minor)', body)
        cat = m.group(1).strip().lower() if m else None
        sev = m.group(2) if m else (sev_section or ('major' if re.match(r'### M\d', head) else 'minor'))
        ids = set(RID.findall(head + body.split('Triage')[0]))
        if rule_section:
            ids.add(rule_section)
        out.append({'report': os.path.basename(path), 'title': head[4:].strip(), 'severity': sev,
                    'category': cat, 'decision': decision(body), 'ids': sorted(ids)})
    return out


def resolve(rid, gold_ids):
    if rid in gold_ids:
        return [rid]
    return [g for g in gold_ids if g.endswith('-' + rid)] if rid.count('-') == 1 else []


summary, per_rule = collections.Counter(), []
for gdir in sorted(glob.glob(os.path.join(GOLD, '*', '*'))):
    hb, topic = gdir.split(os.sep)[-2:]
    gold = json.load(open(os.path.join(gdir, 'gold_set.json'), encoding='utf-8'))
    raw = json.load(open(os.path.join(gdir, '00_raw_rules.json'), encoding='utf-8'))
    gold_ids = [r['id'] for r in gold['rules']]
    raw_ids = {r['id'] for r in raw['rules']}
    match = glob.glob(os.path.join(EVAL, f'{hb}_{topic}_full-corpus_*', '2_match.json'))
    if not match:
        print('no match for', hb, topic, file=sys.stderr); continue
    judge = {g['id']: g for g in json.load(open(match[0], encoding='utf-8'))['gold']}
    touched = collections.defaultdict(list)
    for rep in sorted(glob.glob(os.path.join(gdir, '*_report.md'))):
        for f in findings(rep):
            for rid in f['ids']:
                for g in resolve(rid, gold_ids):
                    touched[g].append(f)
    for g in gold_ids:
        fs = touched.get(g, [])
        fixed = [f for f in fs if f['decision'] == 'fixed']
        fixed_major = [f for f in fixed if f['severity'] == 'major']
        fixed_meaning = [f for f in fixed if (f['category'] or '') not in NON_MEANING]
        st = judge.get(g, {}).get('status', 'n/a')
        rec = {'gold_set': f'{hb}/{topic}', 'id': g, 'judge': st, 'new': g not in raw_ids,
               'fixed_major': len(fixed_major), 'fixed_any': len(fixed), 'fixed_meaning_cat': len(fixed_meaning),
               'rejected_or_ignored': sum(f['decision'] in ('rejected', 'ignored') for f in fs),
               'why': judge.get(g, {}).get('why'),
               'fixes': [f"{f['report'][:2]} {f['title'][:90]} [{f['severity']}, {f['category']}]" for f in fixed]}
        per_rule.append(rec)

json.dump(per_rule, open(os.path.join(os.path.dirname(__file__), 'rawdraft_vs_triage.json'), 'w',
                         encoding='utf-8'), indent=1, ensure_ascii=False)

flag = lambda r: r['judge'] in ('partial', 'missing')
c = collections.Counter()
for r in per_rule:
    explained = r['new'] or r['fixed_any'] > 0
    c['gold'] += 1
    c['flagged'] += flag(r)
    c['flagged_new'] += flag(r) and r['new']
    c['flagged_fixed'] += flag(r) and not r['new'] and r['fixed_any'] > 0
    c['flagged_unexplained'] += flag(r) and not explained
    c['new'] += r['new']
    c['new_flagged'] += r['new'] and flag(r)
    c['major'] += (not r['new']) and r['fixed_major'] > 0
    c['major_flagged'] += (not r['new']) and r['fixed_major'] > 0 and flag(r)
    c['untouched'] += (not r['new']) and r['fixed_any'] == 0
    c['untouched_covered'] += (not r['new']) and r['fixed_any'] == 0 and r['judge'] == 'covered'
    c['minor_only'] += (not r['new']) and r['fixed_any'] > 0 and r['fixed_major'] == 0
    c['minor_only_covered'] += (not r['new']) and r['fixed_any'] > 0 and r['fixed_major'] == 0 and r['judge'] == 'covered'
for k, v in c.items():
    print(f'{k:22s} {v}')
