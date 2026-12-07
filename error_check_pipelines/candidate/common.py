"""Shared helpers for the candidate check pipeline (see candidate_check_pipeline_plan.md).

- where extractions are and where their evaluation outputs go:
    extraction_outputs/<provider>/<model>[/<mode>]/<stem>.json
    -> evaluation_outputs/<provider>/<model>[/<mode>]/<stem>/<step files>
- what an extraction is: handbook, topic, modality and date from its file name, the extractor from
  its folder, the prompt from its .meta.json (or from the modality when there is no meta file);
- tolerant JSON loading, for output that is broken or cut off.
"""
import glob
import hashlib
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
EXTRACTIONS = os.path.join(ROOT, "extraction_outputs")
EVALUATIONS = os.path.join(ROOT, "evaluation_outputs")

# the prompt each modality was extracted with, when an extraction has no .meta.json
MODALITY_PROMPT = {"full-corpus": "formal-rules", "no-images": "no-image-rules", "no-handbook": "no-handbook-rules"}
MODALITIES = list(MODALITY_PROMPT)
NAME = re.compile(r"^(?P<handbook>[a-z]+)_(?P<topic>[a-z-]+)_(?P<modality>full-corpus|no-images|no-handbook)_"
                  r"(?P<date>\d{4}_\d{2}_\d{2})$")


def rel(path):
    return os.path.relpath(path, ROOT).replace("\\", "/")


def all_extractions():
    """Every extraction JSON under extraction_outputs/ (not the .meta.json files), sorted."""
    paths = glob.glob(os.path.join(EXTRACTIONS, "**", "*.json"), recursive=True)
    return sorted(p for p in paths if not p.endswith(".meta.json"))


class Extraction:
    """One candidate extraction file and what is known about it."""

    def __init__(self, path):
        self.path = os.path.abspath(path)
        if not self.path.startswith(EXTRACTIONS + os.sep):
            raise ValueError(f"not under extraction_outputs/: {path}")
        self.stem = os.path.splitext(os.path.basename(self.path))[0]
        m = NAME.match(self.stem)
        if not m:
            raise ValueError(f"file name is not <handbook>_<topic>_<modality>_<YYYY_MM_DD>.json: {path}")
        self.handbook, self.topic, self.modality, self.date = m.group("handbook", "topic", "modality", "date")
        parts = os.path.relpath(os.path.dirname(self.path), EXTRACTIONS).replace("\\", "/").split("/")
        self.provider, self.model = parts[0], parts[1]
        self.mode = "/".join(parts[2:])  # "" when the model has no mode folder
        self.extractor = "/".join(parts)
        meta_path = self.path[:-len(".json")] + ".meta.json"
        self.meta = json.load(open(meta_path, encoding="utf-8")) if os.path.exists(meta_path) else None
        self.prompt = (self.meta or {}).get("prompt") or MODALITY_PROMPT[self.modality]
        self.out_dir = os.path.join(EVALUATIONS, *parts, self.stem)

    def schema(self):
        path = os.path.join(ROOT, "prompts", self.prompt, "schema.json")
        return json.load(open(path, encoding="utf-8")), path

    def out(self, name):
        os.makedirs(self.out_dir, exist_ok=True)
        return os.path.join(self.out_dir, name)

    def describe(self):
        return {"extraction": rel(self.path), "extractor": self.extractor, "provider": self.provider,
                "model": self.model, "mode": self.mode, "handbook": self.handbook, "topic": self.topic,
                "modality": self.modality, "date": self.date, "prompt": self.prompt}


def sha256_of(*paths):
    h = hashlib.sha256()
    for p in paths:
        h.update(open(p, "rb").read())
    return h.hexdigest()


_corpus_cache = {}


def corpus_ids(handbook):
    """Block, figure and caption ids in the corpus (sentence <span> ids are not citable blocks)."""
    if handbook not in _corpus_cache:
        ids = set()
        for path in glob.glob(os.path.join(ROOT, "corpus", handbook, "*.html")):
            html = open(path, encoding="utf-8").read()
            ids |= set(re.findall(r'<(?!span\b)[a-zA-Z0-9]+\b[^>]*\bid="([^"]+)"', html))
        _corpus_cache[handbook] = ids
    return _corpus_cache[handbook]


# ---------------------------------------------------------------- tolerant JSON loading

def _strip_wrapping(text):
    """Remove a BOM, Markdown code fences and any text before the first { or [."""
    text = text.lstrip("﻿").strip()
    fence = re.search(r"```(?:json)?\s*(.*?)(?:```|$)", text, re.S)
    if fence and not text.startswith(("{", "[")):
        text = fence.group(1).strip()
    starts = [i for i in (text.find("{"), text.find("[")) if i >= 0]
    return text[min(starts):] if starts else text


def _close_truncated(text):
    """Close a JSON text cut off in the middle: end an open string, drop a dangling key, comma or
    colon, then close every open bracket. Returns the closed text (it may still not parse)."""
    stack, in_str, esc = [], False, False
    for ch in text:
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
        elif ch == '"':
            in_str = True
        elif ch in "{[":
            stack.append("}" if ch == "{" else "]")
        elif ch in "}]" and stack:
            stack.pop()
    if in_str:
        text += '"'
    text = re.sub(r'(,\s*"[^"]*"\s*:?\s*|,\s*|:\s*)$', "", text.rstrip())
    return text + "".join(reversed(stack))


def load_tolerant(text):
    """Parse model output as JSON, repairing it if needed.

    Returns (data, how): how is "valid" when the text parsed as is, otherwise a short description
    of the repair. Raises ValueError when nothing can be recovered."""
    try:
        return json.loads(text), "valid"
    except ValueError:
        pass
    body = _strip_wrapping(text)
    try:
        return json.loads(body), "removed text around the JSON"
    except ValueError:
        pass
    # cut off: close it; if that fails, cut back to the last complete object and close again
    cut = body
    for _ in range(200):
        try:
            return json.loads(_close_truncated(cut)), "closed truncated JSON (cut-off end dropped)"
        except ValueError:
            pass
        end = cut.rfind("}", 0, len(cut) - 1)
        if end <= 0:
            break
        cut = cut[:end + 1]
    raise ValueError("no JSON could be recovered")
