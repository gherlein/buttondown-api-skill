---
name: buttondown-api-skill
description: "Use when working with the Buttondown newsletter API (api.buttondown.com/v1): reading or changing subscribers, emails and drafts, the RSS-to-email feed and its template, newsletter settings (sender name, header, footer, CSS, welcome and confirmation emails), tags, automations, webhooks, imports, exports, events and analytics. Triggers on - Buttondown, buttondown.com, newsletter API, subscriber count, list subscribers, create a draft email, send a test email, send-draft, publish email, schedule a newsletter, RSS to email, external_feeds, feed template, from_name, sender name shows username, open rate, click rate, email analytics, webhook signature, X-Buttondown-Signature, import subscribers CSV, export subscribers, double opt-in, unactivated subscriber, X-Buttondown-Collision-Behavior, X-API-Version, em_ id, sub_ id."
---

# Buttondown API

Buttondown is a newsletter platform. Almost everything in its web UI is also in the REST API: 78 paths, documented by an OpenAPI spec at `https://docs.buttondown.com/openapi.json`.

- `references/endpoints.md`: every endpoint with its query params, body fields and responses.
- `references/schemas.md`: every object and enum, with field descriptions and defaults.

Both files are generated from the spec by `scripts/gen_reference.py`. Grep them rather than guessing a field name. If a field you need is missing, regenerate them (`python3 -I scripts/gen_reference.py`), since the API changes often.

## Safety first: some calls send real email

These calls mail real people and can't be taken back. Never make one unless the user has explicitly asked for that send in this conversation:

| Call | Why it sends |
|---|---|
| `POST /emails` **without** `"status"` | **`status` defaults to `about_to_send`. Creating an email with no status sends it to the whole list.** Always pass `"status": "draft"` unless the user asked to send. |
| `POST/PATCH /emails...` with `status` `about_to_send` or `scheduled` | Queues the send (now, or at `publish_date`). |
| `POST /emails/{id}/publish` | Publishes and sends. Sends now if there's no `publish_date`. |
| `POST /subscribers/{id_or_email}/emails/{email_id}` | Sends one email to one subscriber. |
| `POST /bulk_actions` with `type: send_emails` | Bulk send. |
| `POST /automations/{id}/invoke` | Runs an automation, which may send email. |

Safe ways to preview:
- `POST /emails/{id}/send-draft` with `{"recipients": ["me@example.com"]}` sends a test to only the listed addresses.
- `GET /emails/{id}/renders?target=email` returns the rendered HTML without sending anything.

If you queued a send by mistake, PATCH the email back to `{"status": "draft"}` immediately. Buttondown leaves a few minutes before sending starts.

Other things that need the user's OK first:
- Any `DELETE`. Since API version 2024-09-30, `DELETE /subscribers/{x}` **deletes** the subscriber outright; it doesn't just unsubscribe them.
- Creating subscribers with `"type": "regular"`, which **skips double opt-in**.
- Changing newsletter settings.
- Creating webhooks.

`GET /newsletters` returns the newsletter's own `api_key`. Never print that field.

`scripts/bd.py` enforces all of this. It refuses the sending calls unless you pass `--yes-send`, and refuses DELETE unless you pass `--yes-delete`.

## Auth, keys, versions

- **Header:** `Authorization: Token <key>`. Note the word `Token`, not `Bearer`. A bad key returns 401 `authentication_invalid`.
- **Getting a key:** Buttondown → **API → Keys** (buttondown.com/requests). Keys have per-area permissions, each `none`/`read`/`write`:
  - `subscriber`, `email`, `sending`
  - `administrivia` (newsletter settings), `automations`, `forms`, `styling`, `surveys`

  A missing permission returns 403. Suggest the least access the task needs, e.g. read on `subscriber` and `email` for stats. The primary key always has full access.
- **Key storage convention:** a file the user creates themselves, readable only by them, e.g. `~/keys/buttondown/<name>` holding `export BUTTONDOWN_KEY=...`.
  - Never ask for the key in chat.
  - Never echo it.
  - Read it with `split("=", 1)[-1]`.
  - `scripts/bd.py` reads `$BUTTONDOWN_API_KEY`, then `$BUTTONDOWN_KEY_FILE`, then `~/keys/buttondown/gherlein`.
- **Versioning:** send `X-API-Version: 2026-11-10` (current as of this writing) so the response shapes don't change underneath you. Without it, the newsletter's pinned version applies. An unknown version returns 422 `invalid_api_version`. Breaking changes worth knowing:
  - 2024-08-01: subscriber `email` became `email_address`; `subscriber_type` became `type`.
  - 2024-08-15: emails use `filters` instead of `included_tags`/`excluded_tags`.
  - 2025-06-01: `GET /emails` no longer defaults to sent emails only, and date filters became `__start`/`__end`.
  - 2026-01-01: IDs are TypeIDs (`sub_…`, `em_…`) instead of UUIDs.
  - 2026-11-10: event types are `subscriber.clicked`, not `clicked`.
- **Multi-newsletter accounts:** pass the `Buttondown-Context` header to pick the newsletter.
- **No key needed:** `GET /public/emails/{username}?q=` lists a newsletter's **published** archive. Drafts never appear there. `GET /ping` checks the API is up.

## Conventions

- **Pagination:** list responses are `{"count", "next", "previous", "results"}`. Follow `next` until it's `null`; there are also RFC 5988 `Link` headers. `page=N` jumps to a page. `count` is the total across all pages, so **one request gives you a count**. `GET /events` also supports cursor paging: pass an empty `cursor=`, then follow `next`, and never build cursors by hand.
- **Filtering:** use query params.
  - Repeat a param to OR values: `status=draft&status=scheduled`.
  - Prefix with `-` to negate: `-status=draft`, `-type=unsubscribed`.
  - Date ranges are `field__start` / `field__end`.
- **Ordering:** `ordering=field` or `ordering=-field`, one field only. Use `ordering=metadata:key` for metadata.
- **Expansion:** `expand=subscriber` and similar inline related objects, on the endpoints that list `expand`.
- **Errors:**
  - Most errors are `{"code", "detail", "metadata"}`, where `metadata.documentation_url` points at the fix.
  - Schema failures, such as unknown fields, return 422 with `detail` as a list of `{type, loc, msg}`. `extra_forbidden` means you sent a field that doesn't exist.
  - A non-JSON body returns `"Cannot parse request body"`.
- **Rate limits:**
  - 600 requests/minute overall. A 429 comes with `Retry-After`; the `X-RateLimit-*` headers are on every response.
  - **`POST /subscribers` is limited to 100/day.** Past that it returns **400, not 429**, pointing you to `POST /imports`. Use imports for bulk adds.
- **Idempotency:** add `X-Idempotency-Key: <uuid>` to any create you might retry. A retry with the same key gets the original response back and doesn't create a duplicate.

## Resource map

| Area | Endpoints | Notes |
|---|---|---|
| Account / newsletter | `GET /accounts/me`, `GET/PATCH /newsletters/{id}`, `GET /newsletters/{id}/sending-domain`, `/hosting-domain` | Settings fields: `from_name` (the sender display name), `reply_to_address`, `header`, `footer`, `css`, `web_css`, `template`, `custom_email_template`, `description`, `timezone`, `custom_subscription_confirmation_email_*` (opt-in email) and `custom_subscription_confirmed_email_*` (welcome email). |
| Subscribers | `/subscribers`, `/subscribers/{id_or_email}`, `.../send-reminder`, `.../send-magic-link`, `.../referrals`, `.../automations` | `id_or_email` takes an email address directly. `type` is the lifecycle state (below). |
| Tags / segments | `/tags`, `/tags/{id}/analytics`, `/segments` | Email audience filters take the tag **ID**, not its name. Subscriber `tags` take names and create missing tags. |
| Emails | `/emails`, `/emails/{id}`, `.../send-draft`, `.../publish`, `.../renders`, `.../analytics`, `.../history` | See "Emails" below. |
| RSS-to-email | `/external_feeds`, `/external_feeds/{id}`, `/external_feeds/{id}/items` (GET lists items, POST polls now) | See "RSS feeds" below. |
| Automations | `/automations`, `.../invoke`, `.../send-draft`, `.../analytics` | `trigger` is an event type (e.g. `subscriber.confirmed`). `actions[]` is `{type, metadata, timing}`, with types like `send_email`, `add_tags`, `send_post_request`. |
| Events and analytics | `GET /events` (filter by `event_type`, `email_id`, `subscriber_id`, `automation_id`), `GET /emails/{id}/analytics` | Analytics gives `recipients`, `deliveries`, `opens`, `clicks`, `unsubscriptions`, `complaints`, `page_views_7/30/lifetime`, `subscriptions`, failure breakdowns. Open/click **rates** live on each email and subscriber (`open_rate`, `click_rate`), and you can filter by them. |
| Webhooks | `/webhooks`, `.../test`, `.../attempts` | Payload is `{"event_type", "data": {...ids}}`. With `signing_key` set, check `X-Buttondown-Signature: sha256=<hex HMAC-SHA256 of the raw body>` using `hmac.compare_digest`. |
| Bulk | `POST /bulk_actions` `{type, metadata: {ids: [...]}}`, then poll `GET /bulk_actions/{id}` | Types include `apply_tags`, `delete_subscribers`, `unsubscribe_subscribers`, `send_reminders`, `send_emails`, `reprocess_skipped_external_feed_items`. Statuses: `not_started`, `in_progress`, `processed`, `failed`. |
| Imports / exports | `POST /imports` (multipart `file`, optional `metadata` JSON string), `POST /exports` `{collections: [...], format}` | Both run asynchronously; poll by ID. A single column of emails starts importing immediately. Anything else waits for `PATCH {"status": "in_progress"}`. Column mapping: `{"email_column": 0, "metadata_columns": {...}}`. |
| Other | `/attachments`, `/images`, `/snippets`, `/forms`, `/surveys`, `/survey_responses`, `/comments`, `/notes`, `/users`, `/prices`, `/coupons`, `/advertising_units`, `/books`, `/api_requests` | `/api_requests` is the key's own request log, useful for debugging. |

## Subscribers

- **Types:**
  - `unactivated`: hasn't clicked the opt-in link yet.
  - `regular`: active.
  - `unsubscribed`, `undeliverable` (bounced), `complained` (spam report), `removed`, `blocked`.
  - Paid-tier states: `premium`, `trialed`, `gifted`, `churning`, `churned`, `past_due`, `paused`, `unpaid`, `upcoming`.
  - Only `regular`, `unsubscribed`, `gifted` and `unpaid` can be set through the API.
- **Counting:**
  - Active: `GET /subscribers?type=regular` and read `count`.
  - Pending confirmation: `type=unactivated`.
  - New this week: add `date__start=YYYY-MM-DD`.
  - By signup tag: `tag=<name>`.
- **Creating:** `POST /subscribers {"email_address", "tags", "metadata", "notes", "referrer_url", "utm_*"}`.
  - Double opt-in applies by default: the subscriber starts as `unactivated` and gets a confirmation email.
  - `"type": "regular"` skips opt-in. Only do that for people who actually asked to subscribe.
  - If the address already exists, it returns 400. Use the header `X-Buttondown-Collision-Behavior: add` (merge, and resubscribe if unsubscribed) or `overwrite`. Better still, `PATCH /subscribers/{email}`.
  - A 400 `newsletter_not_accepting_subscribers` means the plan limit was hit or the newsletter is under review.
- **Nudging:** `POST /subscribers/{x}/send-reminder` re-sends the opt-in email to an `unactivated` subscriber. That emails a real person, so ask first.

## Emails

- **Status flow:**
  - `draft` → `about_to_send` → `in_flight` → `sent`
  - `scheduled` (needs `publish_date`) → `in_flight`
  - RSS feeds create `managed_by_rss` emails, which become `draft` or `about_to_send` depending on the feed's behavior.
  - Others: `paused`, `throttled`, `partially_sent`, `errored`, `imported`, `transactional`.
- **Draft workflow:**
  1. `POST /emails {"subject", "body", "status": "draft"}`
  2. `PATCH /emails/{id}` to edit.
  3. `POST /emails/{id}/send-draft {"recipients": [...]}` to test.
  4. The user approves.
  5. `POST /emails/{id}/publish`, or `PATCH {"status": "scheduled", "publish_date": ISO}`.
- **Body format:** auto-detected as Markdown (`plaintext` mode) or rich HTML (`fancy` mode). To force a mode, start the body with `<!-- buttondown-editor-mode: plaintext -->` or `<!-- buttondown-editor-mode: fancy -->`.
  - Mixing in raw HTML tags while the body is in the WYSIWYG/fancy editor can make them show up as literal `<h2>` text. Use Markdown in plaintext mode.
  - A body starting with YAML front matter (`---`) is rejected with `body_contains_frontmatter`. If that's intended, send the `X-Buttondown-Live-Dangerously: true` header.
- **Audience:** `filters` is `{"filters": [{"field": "subscriber.tags", "operator": "contains", "value": "<tag id>"}], "groups": [], "predicate": "and"}`. Operators: `equals`, `not_equals`, `contains`, `not_contains`, `is_empty`, `is_not_empty`, `greater_than`, `less_than`. An empty filter means everyone.
- **Archive:** `archival_mode` is one of `enabled`, `disabled`, `enabled_for_subscribers`, `enabled_for_paid_subscribers`, `archive_only`. Also `slug`, `canonical_url`, `description` and `image` (used for the web and social preview).
- **Listing:** `GET /emails?status=draft&ordering=-creation_date`. Use `excluded_fields=body` to keep big lists small. You can also filter by `subject`, `publish_date__start`, `open_rate__start`, and others.

## RSS feeds (RSS-to-email)

- **Fields:** an external feed has `url`, `behavior`, `cadence`, `cadence_metadata`, `subject`, `body`, `filters`, `label`, `status`, `skip_old_items`, `metadata`.
  - `behavior`: `draft` creates a draft per run for review; `emails` sends automatically.
  - `cadence`: `every` (each new item; Buttondown polls about every 30 minutes), `daily`, `weekly` or `monthly`.
  - `cadence_metadata`:
    - `time`: a string hour `"0"`–`"23"`, with no minutes.
    - `weekday` for weekly, e.g. `monday`.
    - `monthday` for monthly: `"1"`–`"31"`, a weekday name, `firstday` or `lastday`.
    - A missing required key returns 400 `cadence_metadata_invalid`.
  - `status`: `active`, `inactive`, `failing` (it goes inactive after three failed fetches), `deleted`.
- **Templates:** `subject` and `body` are Django-style templates.
  - A per-item feed gets `item`. A digest (daily/weekly/monthly) loops over `{% for item in items %}`. Digests can't use the `every` cadence.
  - Item fields: `item.title`, `item.url`, `item.description` (Hugo puts the summary before `<!--more-->` here), `item.content`, `item.enclosure` (image), `item.publish_date`.
  - Filters such as `|date:"l, F j"`, `|truncatewords_html:100` and `|safe` (for HTML descriptions) work, and `{% now "F j, Y" %}` gives the current date.
  - **`items` only exists when the feed renders the email.** Pasting the template into a normal email or test renders an empty loop.
- **Item lifecycle:** `unprocessed` → `queued` → `processed` (email created) or `errored`.
  - `irrelevant` means the item has no date or predates the feed.
  - `skipped` means the feed was inactive.
  - `GET /external_feeds/{id}/items` shows them, and `POST` on the same path polls now.
  - Re-running skipped items: `POST /bulk_actions {"type": "reprocess_skipped_external_feed_items", ...}`. PATCHing the feed no longer does it.
- **No "regenerate":** there's no endpoint to rebuild a draft the feed already made. Changing the template only affects future drafts. To fix an existing draft, render the body yourself (fetch the RSS, apply the same template) and `PATCH /emails/{id} {"body": ...}`.

## Using scripts/bd.py

```bash
B=~/src/skills/buttondown-api-skill/scripts/bd.py    # or wherever this skill is installed
python3 -I $B count /subscribers type=regular                    # active subscribers
python3 -I $B count /subscribers type=unactivated                # waiting on opt-in
python3 -I $B get /emails status=draft ordering=-creation_date excluded_fields=body
python3 -I $B get /emails/em_XXXX                                # one email, with body
python3 -I $B get /emails/em_XXXX/analytics
python3 -I $B get /external_feeds                                # feed config + template
python3 -I $B get /events event_type=subscriber.opened email_id=em_XXXX --all
python3 -I $B get /public/emails/USERNAME                        # no key needed
echo '{"from_name": "Jane Doe"}' | python3 -I $B patch /newsletters/NEWSLETTER_ID --json -
echo '{"subject":"Hi","body":"...","status":"draft"}' | python3 -I $B post /emails --json -
echo '{"recipients":["me@example.com"]}' | python3 -I $B post /emails/em_XXXX/send-draft --json -
```

- Add headers with `-H 'X-API-Version: 2026-11-10'`.
- The script retries 429s after `Retry-After`.
- It exits 1 on HTTP errors and prints the error JSON.
- `--all` follows `next` and merges the `results`.

## Without the script (curl)

```bash
source ~/keys/buttondown/<name>      # defines BUTTONDOWN_KEY
curl -s -H "Authorization: Token $BUTTONDOWN_KEY" -H "X-API-Version: 2026-11-10" \
  "https://api.buttondown.com/v1/subscribers?type=regular" | jq .count
```

Run curl in a way that keeps the key out of the transcript: source the file and don't echo the variable.

## Gotchas seen in practice

- **Sender shows as the username** (e.g. "gherlein" in Gmail): `from_name` is empty. Apple Mail hides this by showing the contact-card name instead. Fix: `PATCH /newsletters/{id} {"from_name": "Full Name"}`.
- **Feed template HTML shows as literal tags:** the body was pasted into the fancy/WYSIWYG editor. Use Markdown, or force plaintext mode with the editor-mode comment.
- **The first feed run pulls in a backlog:** every unprocessed recent item lands in the first digest. Set `skip_old_items: true` before activating the feed if you only want new posts.
- **Drafts are private:** `/public/emails/{username}` returns only published issues.
- The UI's "Feeds" page has moved around, and the docs still link to `buttondown.com/feeds`. With the API you don't need to find it: `GET /external_feeds`.
