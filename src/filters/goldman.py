"""Goldman Sachs analyst program roles.

At Goldman, Analyst is the entry-level title. Senior Analyst, VP, and
Director postings are a different class and stay out.
"""

from __future__ import annotations

import re

from src.models import Job

_COMPANY_RE = re.compile(r"\bgoldman(?:\s+sachs)?\b", re.IGNORECASE)
_ANALYST_RE = re.compile(r"\banalysts?\b", re.IGNORECASE)
_SENIOR_RE = re.compile(
    r"\b(senior|sr\.?|vice\s+president|\bvp\b|director|managing|principal|lead|manager)\b",
    re.IGNORECASE,
)


def is_goldman_analyst_role(job: Job) -> bool:
    if not _COMPANY_RE.search(job.company or ""):
        return False
    title = job.title or ""
    if not _ANALYST_RE.search(title):
        return False
    if _SENIOR_RE.search(title):
        return False
    return True
