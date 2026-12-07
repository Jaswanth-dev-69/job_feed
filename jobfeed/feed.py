"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c, c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = [int (n) for n in re.findall(r"\d+", e)]
    return min(nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    exp = job["experience"] if isinstance(job, dict) else job
    return min_years(exp) == 0
def _norm(s):
    return " ".join(str(s).lower().split())

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (_norm(j["company"]), _norm(j["title"]), _norm(j["city"]))
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out
def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city, role text and freshness; newest first."""
    out = []
    for j in jobs:
        if city and _norm(j["city"]) != _norm(city):
            continue
        if role_contains and _norm(role_contains) not in _norm(j["title"]):
            continue
        if fresher_only and not is_fresher(j):
            continue
        out.append(j)
    # ISO dates (YYYY-MM-DD) sort correctly as text; missing dates go last
    return sorted(out, key=lambda j: str(j.get("posted", "")), reverse=True)
