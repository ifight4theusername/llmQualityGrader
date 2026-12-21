"""Minimal OpenAI-compatible client (standard library only)."""
import json
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request


def normalize_base_url(raw: str, port: str | int | None) -> list[str]:
    """Turn user input ('host', 'host:port', 'https://host/v1', ...) into candidate base URLs ending in /v1.
    Without a scheme, https is tried first, then http."""
    raw = raw.strip().rstrip("/")
    schemes = [""] if "://" in raw else ["https://", "http://"]
    out = []
    for s in schemes:
        u = urllib.parse.urlsplit(s + raw)
        host = u.hostname or ""
        if ":" in host:  # IPv6 literal
            host = f"[{host}]"
        p = str(port).strip() if port not in (None, "") else (str(u.port) if u.port else "")
        netloc = host + (f":{p}" if p else "")
        path = u.path.rstrip("/")
        if not path.endswith("/v1"):
            path = path + "/v1"
        out.append(urllib.parse.urlunsplit((u.scheme, netloc, path, "", "")))
    return out


def _req(url, body=None, api_key=None, timeout=30):
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method="POST" if data else "GET")
    with urllib.request.urlopen(req, timeout=timeout, context=ssl.create_default_context()) as r:
        return json.load(r)


def list_models(base_url, api_key=None, timeout=20):
    return _req(base_url + "/models", api_key=api_key, timeout=timeout).get("data", [])


class AuthRequired(ConnectionError):
    """The server answered but rejected the request (HTTP 401/403): an API key is needed or wrong."""


def probe(candidates, api_key=None):
    """Return (base_url, models) for the first candidate that answers /models."""
    errs = []
    for c in candidates:
        try:
            return c, list_models(c, api_key)
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):
                raise AuthRequired(f"server rejected the request (HTTP {e.code}): "
                                   + ("the API key was not accepted" if api_key else "it needs an API key"))
            errs.append(f"{c}: {e}")
        except (urllib.error.URLError, OSError, ValueError, json.JSONDecodeError) as e:
            errs.append(f"{c}: {e}")
    raise ConnectionError("no endpoint answered:\n  " + "\n  ".join(errs))


def chat(base_url, model, prompt, *, effort=None, max_tokens=None, temperature=0.0, seed=None,
         extra_body=None, api_key=None, timeout=1800):
    body = {"model": model, "messages": [{"role": "user", "content": prompt}]}
    if temperature is not None:
        body["temperature"] = temperature
    if seed is not None:
        body["seed"] = seed
    if effort:
        body["reasoning_effort"] = effort
    if max_tokens:
        body["max_tokens"] = max_tokens
    if extra_body:
        body.update(extra_body)
    t0 = time.monotonic()
    data = _req(base_url + "/chat/completions", body, api_key, timeout)
    elapsed = time.monotonic() - t0
    ch = data["choices"][0]
    msg = ch.get("message") or {}
    usage = data.get("usage") or {}
    return {
        "answer": msg.get("content") or "",
        "reasoning": msg.get("reasoning_content") or msg.get("reasoning") or "",
        "finish_reason": ch.get("finish_reason"),
        "prompt_tokens": usage.get("prompt_tokens"),
        "completion_tokens": usage.get("completion_tokens"),
        "reasoning_tokens": (usage.get("completion_tokens_details") or {}).get("reasoning_tokens"),
        "served_model": data.get("model"),
        "system_fingerprint": data.get("system_fingerprint"),
        "elapsed_s": round(elapsed, 3),
    }
