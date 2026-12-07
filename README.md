# buttondown-api-skill

A [Claude Code](https://claude.com/claude-code) skill for the [Buttondown](https://buttondown.com/) newsletter API (`api.buttondown.com/v1`).

It teaches an agent how to:
- read and manage subscribers, drafts, emails, the RSS-to-email feed and its template, newsletter settings, tags, automations, webhooks, imports, exports, events and analytics;
- avoid the calls that send real email by accident.

## Contents

| Path | What it is |
|---|---|
| `SKILL.md` | The skill: auth, conventions, safety rules, resource map, RSS templates, gotchas |
| `references/endpoints.md` | Every endpoint with query params, body fields and responses (generated) |
| `references/schemas.md` | Every object and enum with field descriptions and defaults (generated) |
| `scripts/bd.py` | Small stdlib-only client. It refuses sending calls without `--yes-send` and deletes without `--yes-delete` |
| `scripts/gen_reference.py` | Regenerates `references/` from https://docs.buttondown.com/openapi.json |

## Install

```bash
git clone https://github.com/gherlein/buttondown-api-skill ~/.claude/skills/buttondown-api-skill
```

## API key

Create a key in Buttondown under **API → Keys**, giving it only the permissions you need. Then put it in a file only you can read:

```bash
mkdir -p ~/keys/buttondown && chmod 700 ~/keys/buttondown
echo 'export BUTTONDOWN_KEY=<your key>' > ~/keys/buttondown/<name> && chmod 600 ~/keys/buttondown/<name>
```

`bd.py` looks for the key in this order: `$BUTTONDOWN_API_KEY`, the file named in `$BUTTONDOWN_KEY_FILE`, then `~/keys/buttondown/gherlein`.

```bash
python3 -I scripts/bd.py count /subscribers type=regular
python3 -I scripts/bd.py get /emails status=draft excluded_fields=body
```

## Refreshing the reference

```bash
python3 -I scripts/gen_reference.py
```

## License

MIT
