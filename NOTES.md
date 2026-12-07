# NOTES

**What broke**
- `min_years` returned the last number in a range, so "0-2 years" gave 2 instead of 0.
- `is_fresher` crashed on plain strings and counted "1-3 years" as fresher.
- `dedupe` compared city/title/company case-sensitively, so "Pune" and "pune" weren't duplicates.
- `GET /jobs` returned 500 because `jobs.json` was missing from `data/`.

**What I changed**
- `min_years` now returns the smallest number in the range.
- `is_fresher` accepts a job dict or a string and returns true only for 0 minimum years.
- `dedupe` normalizes company, title and city (lowercase, collapsed spaces) before comparing.
- Added `search(jobs, city, role_contains, fresher_only)` in `jobfeed/feed.py`, sorted newest first by `posted`.
- Added `api.py` with `GET /jobs?city=&q=&fresher_only=` using FastAPI, reading `data/jobs.json`.

**Threw away**
- Nothing (or: the "0 or 1 years" fresher rule, since the tests require 0).