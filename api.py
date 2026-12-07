import json
from pathlib import Path

from fastapi import FastAPI

from jobfeed.feed import dedupe, search

app = FastAPI()


def load_jobs():
    return json.loads(Path("data/jobs.json").read_text(encoding="utf-8"))


@app.get("/jobs")
def get_jobs(city: str | None = None, q: str | None = None, fresher_only: bool = True):
    jobs = dedupe(load_jobs())
    return search(jobs, city=city, role_contains=q, fresher_only=fresher_only)