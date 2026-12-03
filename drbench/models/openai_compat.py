"""Any server that speaks the OpenAI chat-completions API: a local vLLM server, the OpenAI API, or
OpenRouter (which serves Qwen, Gemini, GPT, Claude and others behind one key).

Settings (in models.yaml): base_url, api_key_env (the environment variable holding the key;
none for a local server), timeout (seconds, default 3600), max_retries (default 2), reset (local
vLLM only: cache-reset endpoints to call before every request, see _reset), cache_control
(OpenRouter with Claude only: send parts marked "cache" as prompt-cache breakpoints, see to_openai).

Params are sent as they are (max_tokens, temperature, top_p, seed, reasoning_effort, ...), except
extra_body, whose keys are added to the request body for options only that server knows: for vLLM
{"chat_template_kwargs": {"enable_thinking": false}} turns Qwen's thinking off; for OpenRouter
{"reasoning": {"effort": "high"}} or {"provider": {"order": [...]}}.
"""
import os
import time
import urllib.error
import urllib.request

import openai

from .base import ChatModel, ModelError, ModelResponse


def to_openai(parts, cache_control=False):
    """drbench parts as OpenAI content parts. With cache_control (the preset's setting), a text part
    marked "cache": True also carries Anthropic's cache_control, which OpenRouter passes on to Claude:
    everything up to and including it (system prompt first) is cached and read back by later requests
    with the same prefix. Other servers may refuse the field, so it is sent only when the preset asks."""
    out = []
    for p in parts:
        if p["type"] == "text":
            out.append({"type": "text", "text": p["text"]})
            if cache_control and p.get("cache"):
                out[-1]["cache_control"] = {"type": "ephemeral"}
        else:
            out.append({"type": "image_url", "image_url": {"url": f"data:{p['media_type']};base64,{p['data']}"}})
    return out


class OpenAICompatibleModel(ChatModel):
    provider = "openai"

    def __init__(self, *args, **kw):
        super().__init__(*args, **kw)
        self._client = None

    @property
    def client(self):
        if self._client is None:
            env = self.settings.get("api_key_env")
            key = os.environ.get(env) if env else "none"
            if not key:
                raise ModelError(f"{self.name}: set {env} (in the environment or in .env)")
            self._client = openai.OpenAI(base_url=self.settings["base_url"], api_key=key,
                                         timeout=self.settings.get("timeout", 3600),
                                         max_retries=self.settings.get("max_retries", 2))
        return self._client

    def request(self, content, system=None, json_schema=None):
        messages = ([{"role": "system", "content": system}] if system else []) + \
                   [{"role": "user", "content": to_openai(self._check(content),
                                                          self.settings.get("cache_control", False))}]
        kw = {"model": self.model, "messages": messages, **self.params}
        if json_schema:
            kw["response_format"] = {"type": "json_schema",
                                     "json_schema": {"name": "answer", "schema": json_schema, "strict": True}}
        return kw

    def _reset(self):
        """Call the server's cache-reset endpoints named in the preset's `reset` (vLLM development
        endpoints, e.g. reset_encoder_cache; the server needs VLLM_SERVER_DEV_MODE=1). vLLM keeps the
        image embeddings of earlier requests, and what is left of them changes how a long prompt
        with many images is split into steps, which changes the answer even at temperature 0.
        Starting every request from an empty cache makes the same request give the same answer."""
        root = self.settings["base_url"].rstrip("/").removesuffix("/v1")
        for name in self.settings.get("reset") or []:
            try:
                urllib.request.urlopen(urllib.request.Request(f"{root}/{name}", method="POST"), timeout=60).read()
            except (urllib.error.URLError, OSError) as e:
                raise ModelError(f"{self.name}: could not call {root}/{name} before the request: {e}") from e

    def complete(self, content, system=None, json_schema=None):
        kw = self.request(content, system, json_schema)
        self._reset()
        start = time.time()
        try:
            resp = self.client.chat.completions.create(**kw)
        except openai.AuthenticationError as e:
            raise ModelError(f"{self.name}: the API key was not accepted ({self.settings.get('api_key_env')})") from e
        except openai.NotFoundError as e:
            raise ModelError(f"{self.name}: unknown model {self.model} at {self.settings['base_url']}: {e.message}") from e
        except openai.BadRequestError as e:
            raise ModelError(f"{self.name}: the request was refused: {e.message}") from e
        except openai.RateLimitError as e:
            raise ModelError(f"{self.name}: rate limited, also after retries: {e.message}") from e
        except openai.APIStatusError as e:
            raise ModelError(f"{self.name}: API error {e.status_code}: {e.message}") from e
        except openai.APIConnectionError as e:
            raise ModelError(f"{self.name}: cannot reach {self.settings['base_url']} (is the server running?)") from e
        raw = resp.model_dump()
        choice = raw["choices"][0] if raw.get("choices") else {}
        msg = choice.get("message") or {}
        usage = raw.get("usage") or {}
        details = usage.get("prompt_tokens_details") or {}   # OpenRouter: cached_tokens, cache_write_tokens
        return ModelResponse(
            text=msg.get("content") or "",
            reasoning=msg.get("reasoning_content") or msg.get("reasoning") or "",   # vLLM / OpenRouter
            stop_reason=choice.get("finish_reason") or "",
            model=raw.get("model") or self.model,
            usage=usage,
            input_tokens=usage.get("prompt_tokens") or 0,              # includes the cached parts
            cache_write_tokens=details.get("cache_write_tokens") or 0,
            cache_read_tokens=details.get("cached_tokens") or 0,
            output_tokens=usage.get("completion_tokens") or 0,
            reasoning_tokens=(usage.get("completion_tokens_details") or {}).get("reasoning_tokens") or 0,
            seconds=round(time.time() - start, 1),
            request_id=raw.get("id") or "",
            raw=raw,
        )
