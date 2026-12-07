#!/usr/bin/env python3
"""Regenerate references/endpoints.md and references/schemas.md from Buttondown's OpenAPI spec.

Usage: python3 -I scripts/gen_reference.py [openapi.json]
Without an argument it downloads https://docs.buttondown.com/openapi.json.
"""
import json
import os
import sys
import urllib.request
from datetime import date

SPEC_URL = "https://docs.buttondown.com/openapi.json"
HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "..", "references")
METHODS = ["get", "post", "put", "patch", "delete"]


def load(arg):
    if arg:
        return json.load(open(arg))
    with urllib.request.urlopen(SPEC_URL, timeout=30) as r:
        return json.load(r)


def main():
    d = load(sys.argv[1] if len(sys.argv) > 1 else None)
    S = d["components"]["schemas"]

    def tname(s):
        if not s:
            return ""
        if "$ref" in s:
            return s["$ref"].split("/")[-1]
        if s.get("type") == "array":
            return f"{tname(s.get('items', {}))}[]"
        for k in ("anyOf", "oneOf", "allOf"):
            if k in s:
                parts = [tname(x) for x in s[k] if x.get("type") != "null"]
                return " | ".join(parts) or "null"
        return s.get("type", "object")

    def fields(n):
        s = S.get(n, {})
        req = set(s.get("required", []))
        return ", ".join(f"`{k}`{'*' if k in req else ''}" for k in s.get("properties", {}))

    stamp = f"Generated {date.today()} from {SPEC_URL} by scripts/gen_reference.py. Do not edit by hand."
    out = ["# Buttondown API endpoints", "", stamp, "",
           "Base URL `https://api.buttondown.com/v1`. Auth header `Authorization: Token $BUTTONDOWN_API_KEY`.",
           "`*` marks a required body field. Every endpoint can also return 401 (no/bad key) and 429 (rate limited);",
           "those are left out below. Field details: references/schemas.md.", ""]
    groups = {}
    for p in sorted(d["paths"]):
        groups.setdefault(p.strip("/").split("/")[0], []).append(p)
    used = set()
    for g, paths in groups.items():
        out += [f"## {g}", ""]
        for p in paths:
            for m in METHODS:
                o = d["paths"][p].get(m)
                if not o:
                    continue
                out.append(f"### `{m.upper()} {p}`: {o.get('summary', '')}")
                desc = (o.get("description") or "").strip()
                if desc and desc != o.get("summary"):
                    out.append(desc.split("\n\n")[0].replace("\n", " ")[:400])
                q = [x for x in o.get("parameters", []) if x.get("in") == "query"]
                h = [x for x in o.get("parameters", []) if x.get("in") == "header"]
                if q:
                    out.append("- Query: " + ", ".join(f"`{x['name']}`" for x in q))
                if h:
                    out.append("- Headers: " + ", ".join(f"`{x['name']}`" for x in h))
                for ct, c in o.get("requestBody", {}).get("content", {}).items():
                    n = tname(c.get("schema", {}))
                    if n in S:
                        used.add(n)
                        out.append(f"- Body `{n}` ({ct}): {fields(n)}")
                    else:
                        props = c.get("schema", {}).get("properties", {})
                        out.append(f"- Body ({ct}): " + ", ".join(f"`{k}`" for k in props))
                ok, errs = [], []
                for code, r in o.get("responses", {}).items():
                    c = (r.get("content") or {}).get("application/json", {})
                    n = tname(c.get("schema", {})) if c else ""
                    if code.startswith("2"):
                        ok.append(f"{code} `{n}`" if n else code)
                        if n in S:
                            used.add(n)
                    elif code not in ("401", "429"):
                        errs.append(code)
                out.append("- Returns: " + ", ".join(ok) + (f"; errors {', '.join(errs)}" if errs else ""))
                out.append("")
    open(os.path.join(REF, "endpoints.md"), "w").write("\n".join(out))

    # schemas: every enum, plus every object reachable from an endpoint
    def walk(n, seen):
        if n in seen or n not in S:
            return
        seen.add(n)
        for v in S[n].get("properties", {}).values():
            for sub in [v] + v.get("anyOf", []) + [v.get("items", {})]:
                r = sub.get("$ref") if isinstance(sub, dict) else None
                if r:
                    walk(r.split("/")[-1], seen)
                it = sub.get("items", {}) if isinstance(sub, dict) else {}
                if "$ref" in it:
                    walk(it["$ref"].split("/")[-1], seen)
    reach = set()
    for n in used:
        walk(n, reach)
    so = ["# Buttondown API schemas", "", stamp, "", "## Enums", ""]
    for n in sorted(k for k, v in S.items() if "enum" in v):
        so.append(f"- **{n}**: " + ", ".join(f"`{e}`" for e in S[n]["enum"]))
    so += ["", "## Objects", ""]
    for n in sorted(k for k in reach if "properties" in S[k]):
        s = S[n]
        req = set(s.get("required", []))
        so.append(f"### {n}")
        if s.get("description"):
            so.append(s["description"].strip().split("\n\n")[0].replace("\n", " ")[:300])
        for k, v in s["properties"].items():
            desc = (v.get("description") or "").replace("\n", " ").strip()
            if len(desc) > 220:
                desc = desc[:217] + "..."
            dflt = f" Default `{json.dumps(v['default'])}`." if "default" in v and v["default"] not in ("", None, [], {}) else ""
            so.append(f"- `{k}`{'*' if k in req else ''} ({tname(v)}): {desc}{dflt}")
        so.append("")
    open(os.path.join(REF, "schemas.md"), "w").write("\n".join(so))
    print(f"{len(d['paths'])} paths -> references/endpoints.md; {len(reach)} objects + enums -> references/schemas.md")


if __name__ == "__main__":
    main()
