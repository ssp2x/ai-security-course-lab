#!/usr/bin/env python3
"""OpenRouter client. Key comes from the environment, never printed.

Viewer setup:  export OPENROUTER_API_KEY=your_own_key
In the recording lab the key is injected by a secure credential
store, so the value never appears on screen, in code, or in logs.
"""
import json, os, sys, urllib.request


def chat(model, messages, max_tokens=300):
    body = json.dumps({"model": model, "messages": messages,
                       "max_tokens": max_tokens,
                       "temperature": 0}).encode()
    req = urllib.request.Request(
        "https://openrouter.ai/api/v1/chat/completions", data=body,
        headers={"Content-Type": "application/json"})
    key = os.environ.get("OPENROUTER_API_KEY", "")
    if key:
        req.add_header("Authorization", "Bearer " + key)
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    # Recording-lab fallback: secure credential store injects the key.
    sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
    from dynamic_credentials import add_surrogate_to_request, read_json_response
    add_surrogate_to_request(req, "custom.openrouter",
                             allowed_hosts=["openrouter.ai"])

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a):
            raise RuntimeError("redirect refused")

    with urllib.request.build_opener(NoRedirect()).open(req, timeout=120) as r:
        return read_json_response(r)
