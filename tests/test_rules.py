"""Unit tests for all built-in action-trim lint rules (AT001–AT008)."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from action_trim.parser import parse_workflow
from action_trim.rules import ALL_RULES


def _run_rules(yaml_text: str, filename: str = "ci.yml", repo_root: Path | None = None) -> set[str]:
    doc = parse_workflow(Path(filename), raw_text=yaml_text, repo_root=repo_root)
    ids: set[str] = set()
    for rule in ALL_RULES:
        for finding in rule.check(doc):
            ids.add(finding.rule_id)
    return ids


class RulesTests(unittest.TestCase):
    def test_lean_workflow_has_zero_findings(self) -> None:
        wf = """\
name: CI
on:
  push:
    branches: [main]
    paths-ignore: ["**.md"]
  pull_request:
    paths-ignore: ["**.md"]

permissions:
  contents: read

concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: "pip"
      - run: python3 -m unittest
"""
        self.assertEqual(_run_rules(wf), set())

    def test_bloated_workflow_triggers_expected_rules(self) -> None:
        wf = """\
name: CI
on: [push, pull_request]
jobs:
  build:
    runs-on: ${{ matrix.os }}
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, macos-latest]
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - uses: actions/setup-node@v4
        with:
          node-version: 20
      - run: npm test
"""
        triggered = _run_rules(wf)
        self.assertEqual(
            triggered,
            {"AT001", "AT002", "AT003", "AT004", "AT005", "AT006", "AT007", "AT008"},
        )

    def test_deploy_workflow_skips_concurrency_auto_cancel(self) -> None:
        wf = """\
name: Production Deploy
on:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  deploy:
    runs-on: ubuntu-latest
    timeout-minutes: 20
    steps:
      - uses: actions/checkout@v4
      - run: echo deploy
"""
        triggered = _run_rules(wf, filename="deploy.yml")
        self.assertNotIn("AT001", triggered)

    def test_full_history_allowed_when_git_log_used(self) -> None:
        wf = """\
name: Changelog Check
on:
  pull_request:
    paths-ignore: ["**.md"]
permissions:
  contents: read
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
jobs:
  changelog:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - run: git log --oneline -n 10
"""
        triggered = _run_rules(wf)
        self.assertNotIn("AT007", triggered)

    def test_at003_detects_lockfile_for_autofix(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "pnpm-lock.yaml").write_text("lockfileVersion: '9.0'\n", encoding="utf-8")
            wf = """\
name: Node CI
on:
  pull_request:
    paths-ignore: ["**.md"]
permissions:
  contents: read
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/setup-node@v4
        with:
          node-version: 20
"""
            doc = parse_workflow(root / ".github" / "workflows" / "ci.yml", raw_text=wf, repo_root=root)
            from action_trim.rules.at003_setup_cache import MissingSetupCacheRule

            findings = MissingSetupCacheRule().check(doc)
            self.assertEqual(len(findings), 1)
            self.assertIsNotNone(findings[0].fix)
            assert findings[0].fix is not None
            self.assertIn("cache: 'pnpm'", findings[0].fix.new_lines[0])

    def test_rules_at009_to_at012(self) -> None:
        wf = """\
name: Full Stack CI
on:
  pull_request:
    paths-ignore: ["**.md"]
permissions:
  contents: read
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
jobs:
  web:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v4
        with:
          node-version: 20
          cache: 'npm'
      - run: npm install
      - uses: actions/upload-artifact@v4
        with:
          name: dist
          path: dist/
      - uses: docker/build-push-action@v6
        with:
          context: .
"""
        triggered = _run_rules(wf)
        self.assertEqual(triggered, {"AT009", "AT010", "AT011", "AT012"})

    def test_twelve_rules_marked_fixable_in_registry(self) -> None:
        self.assertEqual(len(ALL_RULES), 17)
        fixable_ids = sorted(rule.meta.rule_id for rule in ALL_RULES if rule.meta.fixable)
        self.assertEqual(
            fixable_ids,
            [
                "AT001",
                "AT002",
                "AT003",
                "AT006",
                "AT007",
                "AT009",
                "AT010",
                "AT011",
                "AT012",
                "AT013",
                "AT014",
                "AT016",
            ],
        )

    def test_at009_skips_autofix_for_positional_package_install(self) -> None:
        wf = """\
name: CI
on:
  pull_request:
    paths-ignore: ["**.md"]
permissions:
  contents: read
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - run: npm install lodash
"""
        doc = parse_workflow(Path("ci.yml"), raw_text=wf)
        from action_trim.rules.at009_npm_ci import NpmInstallInCiRule

        findings = NpmInstallInCiRule().check(doc)
        self.assertEqual(len(findings), 1)
        self.assertIsNone(findings[0].fix)

    def test_at011_skips_sha_pinned_actions(self) -> None:
        wf = """\
name: CI
on:
  pull_request:
    paths-ignore: ["**.md"]
permissions:
  contents: read
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@a5ac7e51b41094c92402da3b24376905380afc29
"""
        self.assertEqual(_run_rules(wf), set())


class CacheRestoreKeysTests(unittest.TestCase):
    def _find(self, action="actions/cache@v4", key="${{ runner.os }}-pip-${{ hashFiles('requirements.txt') }}",
              extra="", event="pull_request", job="test", filename="ci.yml"):
        wf = f"""name: CI
on: {event}
jobs:
  {job}:
    runs-on: ubuntu-latest
    steps:
      - uses: {action}
        with:
          path: ~/.cache/pip
          key: {key}
{extra}"""
        return "AT018" in _run_rules(wf, filename)

    def test_hash_key_without_fallback(self):
        self.assertTrue(self._find())
        self.assertTrue(self._find(action="actions/cache@v4.2.0", event="push"))

    def test_literal_key_and_existing_fallback(self):
        self.assertFalse(self._find(key="fixed-cache"))
        self.assertFalse(self._find(extra="          restore-keys: |\n            linux-pip-"))
        self.assertTrue(self._find(extra="          restore-keys: ''"))

    def test_exclude_deliberate_exact_only_or_lookup_only(self):
        self.assertFalse(self._find(extra="          fail-on-cache-miss: true"))
        self.assertFalse(self._find(extra="          lookup-only: true"))
        self.assertFalse(self._find(extra="          lookup-only: ${{ inputs.lookup }}"))
        self.assertTrue(self._find(extra="          fail-on-cache-miss: false"))

    def test_exclude_deploy_reusable_and_other_actions(self):
        self.assertFalse(self._find(job="deploy-production"))
        self.assertFalse(self._find(filename="release.yml"))
        self.assertFalse(self._find(event="workflow_call"))
        self.assertFalse(self._find(action="actions/cache/save@v4"))
        self.assertFalse(self._find(action="actions/cache@v3"))


if __name__ == "__main__":
    unittest.main()
