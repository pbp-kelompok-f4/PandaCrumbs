# Leftover Recipe mobile API

The existing recipe models, website views and database are shared with Flutter.
No migrations are added. Existing public reads, filters and demo-image fallback
remain compatible. Both `/recipes/api/` and `/api/recipes/` expose these actions.

| Method | Route (canonical) | Access / response |
| --- | --- | --- |
| GET | `/recipes/api/` | Public list; `mine` and `saved` require login |
| POST | `/recipes/api/` | Login; creates recipe owned by current user; 201 |
| GET | `/recipes/api/<id>/` | Public detail; 200 |
| PUT, PATCH | `/recipes/api/<id>/` | Owner only; updated object; 200 |
| DELETE | `/recipes/api/<id>/` | Owner only; empty 204 |
| POST | `/recipes/api/<id>/bookmark/` | Login; `{"saved": true}` or `false`; recipe object; 200 |

Create accepts `title`, `ingredients`, `steps`, optional `portions` and `minutes`
(both 1–32767, default 2 and 15), and optional `image_url` (valid URL, max 200).
Title is required, max 120; ingredients and steps are required newline-separated
strings. PATCH accepts a subset. Author, ID, creation date, `is_owner`, and
`is_saved` are read-only. A forged author cannot transfer ownership.

Authenticated non-owners receive 403 on update/delete. Missing IDs receive 404.
Anonymous writes/personal lists receive JSON 403 with language-independent
`code: "not_authenticated"`, allowing Flutter to discard an expired session.
Validation returns field errors with 400. Bookmark operations are idempotent and
only affect the current user's saved list. Recipe deletion uses existing model
cascades (including bookmarks). No other module data is modified.

Use the existing `/auth/login/` and `/auth/logout/` shared session endpoints;
retain cookies after login and subsequent responses. This change does not alter
global authentication, CSRF, CORS or session settings. Use HTTPS in production.
See [CP1 reads and filters](CP1-MOBILE-API.md) for search/query details.

## Verification

Run with an isolated test database:

```sh
python manage.py test recipes main.test_cp1_api
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
```

The focused suite covers owner/guest/other-user permissions, author spoofing,
canonical and alias routes, validation boundaries, private bookmarks, translated
session errors and unchanged website visibility. The existing full-suite failures
are listed in the CP1 document; they also reproduce on main before this change.

The Flutter companion uses these endpoints for actual CRUD and bookmarks.
Merge through a reviewed pull request, then deploy to PWS before distributing the
mobile app. Local integration verification is not evidence of PWS deployment.
