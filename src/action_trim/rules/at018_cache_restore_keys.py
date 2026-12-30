"""AT018: Detect hash-keyed caches lacking fallback restore keys."""

from __future__ import annotations

import re
from typing import List

from action_trim.models import Category, Finding, RuleMeta, Severity, WorkflowDoc
from action_trim.rules.base import Rule

_DEPLOY = re.compile(r"\b(deploy|release|publish|production|prod)\b", re.I)
_CACHE_V4 = re.compile(r"actions/cache@v4(?:\.\d+){0,2}$", re.I)


class MissingCacheRestoreKeysRule(Rule):
    meta = RuleMeta(
        rule_id="AT018",
        slug="cache-missing-restore-keys",
        title="Hash-keyed cache lacks fallback restore keys",
        description="Dependency caches keyed by a file hash may miss after the hash changes.",
        category=Category.SPEED,
        default_severity=Severity.WARNING,
        fixable=False,
    )

    def check(self, doc: WorkflowDoc) -> List[Finding]:
        if doc.trigger is None or not {"push", "pull_request"}.intersection(doc.trigger.events):
            return []
        if _DEPLOY.search(f"{doc.file_path.stem} {doc.name or ''}".replace("_", " ").replace("-", " ")):
            return []

        findings: List[Finding] = []
        for job in doc.jobs:
            if job.uses or _DEPLOY.search(job.job_id.replace("_", " ").replace("-", " ")):
                continue
            for step in job.steps:
                if not _CACHE_V4.fullmatch(step.uses or ""):
                    continue
                params = step.with_params
                if not re.search(r"\bhashFiles\s*\(", params.get("key", ""), re.I):
                    continue
                if params.get("restore-keys", "").strip():
                    continue
                if any(params.get(flag, "false").strip().lower() != "false"
                       for flag in ("fail-on-cache-miss", "lookup-only")):
                    continue
                findings.append(Finding(
                    rule_id=self.meta.rule_id, slug=self.meta.slug,
                    severity=self.meta.default_severity, category=self.meta.category,
                    file_path=doc.file_path, line=step.uses_line or step.line,
                    message=f"actions/cache in job '{job.job_id}' has a hash-based key but no restore-keys.",
                    suggestion=("If cached dependencies can be safely refreshed, consider a fallback prefix "
                                "preserving the OS, runtime and package manager boundaries. Keep exact-only "
                                "keys for artifacts that must match exactly."),
                ))
        return findings
