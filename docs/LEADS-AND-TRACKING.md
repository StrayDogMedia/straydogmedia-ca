# Leads and tracking — 2027 homepage

## Quote form (`index.html#soumission`)

The form posts to `SDM_CONFIG.LEAD_ENDPOINT` in `assets/js/site-config.js`.
Today that is the existing SDM Formspree form, which delivers to straydogmedia.ca@gmail.com.
The success message only appears after the endpoint answers with a 2xx. On failure the visitor's answers stay in the form with a bilingual error and the email address.

Fields sent (multipart form data):

| Field | Notes |
| --- | --- |
| `name`, `email` | Required |
| `organization`, `phone`, `location` | Optional |
| `project_type` | `event`, `business`, `nonprofit`, `municipal`, `other`, `unsure` |
| `event_date`, `coverage_length` | Only when project type is `event` |
| `business_scope` | `one-time`, `ongoing`, `unsure`; only when project type is `business` |
| `services` | Repeated: `video`, `photo`, `livestream`, `reels`, `interviews`, `unsure` |
| `budget` | Optional range: `under-1000`, `1000-2500`, `2500-5000`, `over-5000` |
| `preferred_language` | `fr` or `en` (defaults to the page language) |
| `message` | Free text |
| `language` | Language the page was in |
| `pathway` | Which "What are you working on?" card was clicked, if any |
| `source_page`, `referrer`, `utm_source`, `utm_medium`, `utm_campaign` | Campaign attribution |
| `_subject`, `_gotcha` | Formspree subject line and spam honeypot |

Outreach links can preselect a path: `https://straydogmedia.ca/?type=event#soumission` (also `business`, `nonprofit`).

### Switching to n8n (not built yet)

1. Build an "SDM — Website lead intake" workflow in Seneca (the Dubest one is a model): Webhook (POST, multipart) → drop if `_gotcha` is filled → create one lead in the agreed Notion database → internal summary to Jesse → acknowledgement email in `preferred_language` → follow-up task. Check the current lead database and calendar before wiring; no booking promises in the acknowledgement.
2. Test it with dummy data only.
3. Put the production webhook URL in `LEAD_ENDPOINT`. The form needs no other change.
4. Keep Formspree as the fallback until n8n has run cleanly for a while.

## Analytics (GA4)

Nothing loads until `SDM_CONFIG.GA4_ID` is set **and** the visitor accepts the consent notice (Québec Law 25: tracking off by default). Declining is remembered.

Events pushed to `dataLayer` (and to GA4 when loaded):

| Event | Parameters |
| --- | --- |
| `quote_click` | `location` (header, hero, services), `project_type` |
| `pathway_click` | `pathway` |
| `form_start` | `project_type` |
| `form_submit_success` | `project_type` |
| `video_play` | `video` (English title) |

All events also carry `page_language`. No names, emails, phone numbers or free text are ever sent. Mark `form_submit_success` as the key event in GA4.

## Rebuilding the homepage

`index.html` is generated: edit `tools/build_home.py`, then run `python3 tools/build_home.py index.html`. Every string is a French/English pair; French is the default, as on the rest of the site. Stray Dog Media is always written in the third person.
