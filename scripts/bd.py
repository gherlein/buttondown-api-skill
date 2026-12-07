#!/usr/bin/env python3
"""Minimal Buttondown API client with guards against accidental sends.

Usage:
  bd.py get PATH [key=value ...] [--all]     GET; --all follows `next` and merges `results`
  bd.py count PATH [key=value ...]           print only the `count` of a list endpoint
  bd.py post PATH [--json FILE|-] [--yes-send] [-H 'Name: value' ...]
  bd.py patch PATH [--json FILE|-] [--yes-send] [-H 'Name: value' ...]
  bd.py delete PATH --yes-delete

PATH is relative to https://api.buttondown.com/v1, e.g. /subscribers or emails/em_123.
Repeat a key to send several values (status=draft status=scheduled).

The key comes from $BUTTONDOWN_API_KEY, else from the file in $BUTTONDOWN_KEY_FILE
(default ~/keys/buttondown/gherlein), which may hold a bare token or a line
like `export BUTTONDOWN_KEY=...`. The key is never printed.

Guards: anything that would send mail to subscribers needs --yes-send:
  - POST /emails without "status" (the API defaults to about_to_send, i.e. SEND NOW)
  - POST/PATCH /emails... with status about_to_send / scheduled
  - POST /emails/{id}/publish, /subscribers/{x}/emails/{id}, bulk action send_emails
POST .../send-draft (a test to listed recipients) is allowed without the flag.
DELETE always needs --yes-delete.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://api.buttondown.com/v1"
DEFAULT_KEY_FILE = os.path.expanduser("~/keys/buttondown/gherlein")
SENDING_STATUSES = {"about_to_send", "scheduled"}


def die(msg, code=2):
    print(msg, file=sys.stderr)
    sys.exit(code)


def load_key():
    key = os.environ.get("BUTTONDOWN_API_KEY", "").strip()
    if key:
        return key
    path = os.path.expanduser(os.environ.get("BUTTONDOWN_KEY_FILE", DEFAULT_KEY_FILE))
    try:
        raw = open(path).read().strip()
    except OSError:
        die(f"no API key: set BUTTONDOWN_API_KEY or create {path}")
    return raw.splitlines()[-1].split("=", 1)[-1].strip().strip("'\"")


def request(method, url, key, body=None, headers=None):
    hdrs = {"Accept": "application/json"}
    if key:
        hdrs["Authorization"] = f"Token {key}"
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        hdrs["Content-Type"] = "application/json"
    hdrs.update(headers or {})
    req = urllib.request.Request(url, data=data, method=method, headers=hdrs)
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                raw = r.read()
                return r.status, (json.loads(raw) if raw else None)
        except urllib.error.HTTPError as e:
            raw = e.read()
            if e.code == 429 and attempt < 4:
                time.sleep(int(e.headers.get("Retry-After") or 5) + 1)
                continue
            try:
                return e.code, json.loads(raw)
            except ValueError:
                return e.code, raw.decode(errors="replace")[:500]
    die("gave up after repeated 429s")


def build_url(path, params):
    path = "/" + path.strip("/")
    q = []
    for p in params:
        if "=" not in p:
            die(f"bad query param {p!r}; use key=value")
        q.append(tuple(p.split("=", 1)))
    return BASE + path + ("?" + urllib.parse.urlencode(q) if q else "")


def would_send(method, path, body):
    p = "/" + path.strip("/")
    parts = p.strip("/").split("/")
    if parts[0] == "emails":
        if p.endswith("/publish"):
            return "publishes (sends) the email"
        if p.endswith("/send-draft"):
            return None
        status = (body or {}).get("status")
        if method == "POST" and len(parts) == 1 and status is None:
            return 'creates an email with no "status": the API default is about_to_send (sends now)'
        if status in SENDING_STATUSES:
            return f'sets status "{status}", which sends the email'
    if parts[0] == "subscribers" and len(parts) == 4 and parts[2] == "emails":
        return "sends an email to a subscriber"
    if parts[0] == "bulk_actions" and (body or {}).get("type") == "send_emails":
        return "bulk-sends emails"
    if parts[0] == "automations" and p.endswith("/invoke"):
        return "invokes an automation, which may send email"
    return None


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return
    cmd, path, rest = argv[0].lower(), argv[1], argv[2:]
    flags = {"--all", "--yes-send", "--yes-delete"}
    body, headers, params, opts = None, {}, [], set()
    i = 0
    while i < len(rest):
        a = rest[i]
        if a in flags:
            opts.add(a)
        elif a == "--json":
            i += 1
            src = rest[i]
            body = json.load(sys.stdin if src == "-" else open(src))
        elif a == "-H":
            i += 1
            k, v = rest[i].split(":", 1)
            headers[k.strip()] = v.strip()
        else:
            params.append(a)
        i += 1

    key = None if path.strip("/").startswith("public/") else load_key()
    url = build_url(path, params)

    if cmd in ("get", "count"):
        status, data = request("GET", url, key)
        if status >= 400:
            print(json.dumps(data, indent=2) if not isinstance(data, str) else data)
            sys.exit(1)
        if cmd == "count":
            print(data.get("count"))
            return
        if "--all" in opts and isinstance(data, dict) and "results" in data:
            results = list(data["results"])
            nxt = data.get("next")
            while nxt:
                status, page = request("GET", nxt, key)
                if status >= 400:
                    die(f"HTTP {status} while paging: {page}", 1)
                results.extend(page.get("results", []))
                nxt = page.get("next")
            data = {"count": data.get("count"), "results": results}
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return

    if cmd in ("post", "patch"):
        reason = would_send(cmd.upper(), path, body)
        if reason and "--yes-send" not in opts:
            die(f"refusing: this {reason}. Re-run with --yes-send only if the user asked to send.")
    elif cmd == "delete":
        if "--yes-delete" not in opts:
            die("refusing: DELETE needs --yes-delete (and the user's explicit OK).")
    else:
        die(f"unknown command {cmd!r}")

    status, data = request(cmd.upper(), url, key, body, headers)
    print(f"HTTP {status}", file=sys.stderr)
    if data is not None:
        print(json.dumps(data, indent=2, ensure_ascii=False) if not isinstance(data, str) else data)
    sys.exit(0 if status < 400 else 1)


if __name__ == "__main__":
    main(sys.argv[1:])
