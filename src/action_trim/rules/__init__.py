"""Rule registry for action-trim.

Adding a new rule is a 1-file contribution + 1 line registration here.
See `.claude/skills/add-rule/SKILL.md` and `CONTRIBUTING.md`.
"""

from __future__ import annotations

from typing import List

from action_trim.claude_rules import CLAUDE_RULES
from action_trim.rules.at001_concurrency import MissingConcurrencyRule
from action_trim.rules.at002_timeout import MissingTimeoutRule
from action_trim.rules.at003_setup_cache import MissingSetupCacheRule
from action_trim.rules.at004_duplicate_trigger import DuplicatePushPrTriggerRule
from action_trim.rules.at005_paths_ignore import MissingPathsIgnoreRule
from action_trim.rules.at006_permissions import BroadPermissionsRule
from action_trim.rules.at007_shallow_checkout import UnnecessaryFullHistoryRule
from action_trim.rules.at008_fail_fast import ExpensiveMatrixFailFastRule
from action_trim.rules.at009_npm_ci import NpmInstallInCiRule
from action_trim.rules.at010_artifact_retention import MissingArtifactRetentionRule
from action_trim.rules.at011_outdated_action import OutdatedActionMajorRule
from action_trim.rules.at012_docker_cache import DockerMissingGhaCacheRule
from action_trim.rules.at018_cache_restore_keys import MissingCacheRestoreKeysRule
from action_trim.rules.base import Rule

ALL_RULES: List[Rule] = [
    MissingConcurrencyRule(),
    MissingTimeoutRule(),
    MissingSetupCacheRule(),
    DuplicatePushPrTriggerRule(),
    MissingPathsIgnoreRule(),
    BroadPermissionsRule(),
    UnnecessaryFullHistoryRule(),
    ExpensiveMatrixFailFastRule(),
    NpmInstallInCiRule(),
    MissingArtifactRetentionRule(),
    OutdatedActionMajorRule(),
    DockerMissingGhaCacheRule(),
    *CLAUDE_RULES,
    MissingCacheRestoreKeysRule(),
]


def get_rules(ignore_ids: set[str] | None = None) -> List[Rule]:
    """Return active rules excluding any ignored rule IDs or slugs."""
    if not ignore_ids:
        return list(ALL_RULES)
    normalized = {item.strip().lower() for item in ignore_ids if item.strip()}
    return [
        rule
        for rule in ALL_RULES
        if rule.meta.rule_id.lower() not in normalized
        and rule.meta.slug.lower() not in normalized
    ]
