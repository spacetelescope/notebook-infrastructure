"""
scheduled_ci_report.py

For each repository in a supplied repo list, compares the latest completed
"Notebook CI - Scheduled" GitHub Actions workflow run with the immediately
previous completed run, writes a combined Markdown report, updates a persistent
history JSON file, generates a dashboard Markdown file with trend tables and
Mermaid charts, and writes a structured details JSON payload for a richer UI.

It also augments each repository payload with:
- recent_notebooks_60d: notebooks added to the repository in the last 60 days,
  along with their current pass/fail status and a link to the latest run.

Usage:
    python scheduled_ci_report.py repos.txt report.md history.json dashboard.md details.json

Repo list format:
    One repo per line, in owner/repo form.

Required environment variables:
    GITHUB_TOKEN  – optional but strongly recommended
Optional environment variables:
    WORKFLOW_NAME – defaults to "Notebook CI - Scheduled"
"""

import json
import os
import sys
import time
from datetime import datetime, timezone, timedelta

import requests

TOKEN = os.environ.get("GITHUB_TOKEN", "")
WORKFLOW_NAME = os.environ.get("WORKFLOW_NAME", "Notebook CI - Scheduled")
API_BASE = "https://api.github.com"

HEADERS = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
}
if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"

FILE_ADDED_CACHE = {}


def gh_get(url, params=None):
    retry_delays = (1, 2, 4)
    for delay in retry_delays:
        resp = requests.get(url, headers=HEADERS, params=params, timeout=30)
        if resp.status_code not in (500, 502, 503, 504):
            resp.raise_for_status()
            return resp.json(), resp.headers

        print(f"GitHub API returned {resp.status_code} for {resp.url}. "
              f"Retrying in {delay}s.", file=sys.stderr)
        time.sleep(delay)

    resp = requests.get(url, headers=HEADERS, params=params, timeout=30)
    resp.raise_for_status()
    return resp.json(), resp.headers


def get_workflow_id(repo, workflow_name):
    url = f"{API_BASE}/repos/{repo}/actions/workflows"
    data, _ = gh_get(url, params={"per_page": 100})
    for wf in data.get("workflows", []):
        if wf["name"] == workflow_name:
            return wf["id"]
    raise ValueError(f"Workflow '{workflow_name}' not found in {repo}")


def list_workflow_runs(repo, workflow_id, per_page=20):
    url = f"{API_BASE}/repos/{repo}/actions/workflows/{workflow_id}/runs"
    data, _ = gh_get(url, params={"status": "completed", "per_page": per_page})
    return data.get("workflow_runs", [])


def get_notebook_results(repo, run_id):
    """
    Return {notebook_path: conclusion} for a given run.

    Only jobs whose names contain 'process-notebooks' are considered.
    """
    results = {}
    url = f"{API_BASE}/repos/{repo}/actions/runs/{run_id}/jobs"
    params = {"per_page": 100, "filter": "all"}

    while url:
        data, headers = gh_get(url, params=params)

        for job in data.get("jobs", []):
            name = job.get("name", "")
            if "process-notebooks" not in name:
                continue
