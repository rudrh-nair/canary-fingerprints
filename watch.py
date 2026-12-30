"""Emails the owner (by a GitHub issue) if last month's fingerprint is missing from the 20th on.  January is locked together with February."""
import csv, datetime as dt, os, subprocess, sys


def missing(today, posted, delayed):
    """The period that should be here by now but is not, or None."""
    last = today.replace(day=1) - dt.timedelta(days=1)
    if today.day < 20 or last.month == 1: return None
    p = f"{last:%Y-%m}"; return None if p in posted | delayed else p


def periods(name):
    if not os.path.exists(name): return set()
    with open(name, encoding="utf-8", newline="") as fh: return {r["period"] for r in csv.DictReader(fh)}


def warn(p, owner, gh):
    """Open one issue for each missing month.  It mentions the owner, so that GitHub emails the whole text."""
    title = f"No fingerprint for {p} yet"
    if title in gh("issue", "list", "--state", "all", "--limit", "200", "--json", "title"): return False
    gh("issue", "create", "--title", title, "--body", f"The fingerprint for {p} should be here by now. Check the monthly job.\n\nFor @{owner}"); return True


if __name__ == "__main__":
    p = missing(dt.datetime.now(dt.timezone.utc).date(), periods("fingerprints.csv"), periods("delays.csv")); print("missing:", p)
    if p: warn(p, os.environ["GITHUB_REPOSITORY_OWNER"], lambda *a: subprocess.run(["gh", *a, "-R", os.environ["GITHUB_REPOSITORY"]], check=True, capture_output=True, text=True).stdout)
