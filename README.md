# action-trim

**Fast, zero-dependency linter, safe auto-fixer, interactive Web Studio & Claude Code companion for GitHub Actions CI efficiency, speed, and cost hygiene.**

> `actionlint` catches YAML syntax bugs. `zizmor` catches security flaws. **`action-trim`** catches the CI waste and runaway AI agent loops that burn your GitHub Actions minutes and Claude quota — and fixes them safely in `<50ms` without touching your `# comments`.

[![CI](https://github.com/AiJere23/action-trim/actions/workflows/ci.yml/badge.svg)](https://github.com/AiJere23/action-trim/actions/workflows/ci.yml)
[![CI Efficiency](demo/ci-badge.svg)](demo/action-trim-studio.html)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](pyproject.toml)
[![Dependencies: 0](https://img.shields.io/badge/runtime%20deps-0-brightgreen.svg)](pyproject.toml)

<p align="center">
  <img src="demo/action-trim-fun-demo.gif" alt="action-trim live install, 52/52 tests, and --fix demo" width="840" />
</p>

<p align="center">
  <img src="demo/ci-scorecard.svg" alt="action-trim Before to After CI Efficiency Scorecard (25/F to 90/A)" width="760" />
</p>

> Watch Full HD MP4 players locally: [`demo/watch-fun.html`](demo/watch-fun.html) • [`demo/watch.html`](demo/watch.html) • Interactive offline Studio: [`demo/action-trim-studio.html`](demo/action-trim-studio.html)

---

## Why `action-trim`?

With rapid PR iterations and AI coding agents pushing **3x–5x more commits**, misconfigured GitHub Actions workflows silently burn both runner minutes and AI token budgets:

- **360-minute zombie timeouts:** Missing `timeout-minutes` leaves hung jobs running up to GitHub's 6-hour default (up to **10x** billed cost on macOS!).
- **2x duplicate PR runs:** Unrestricted `push` + `pull_request` triggers and missing `concurrency.cancel-in-progress: true` run obsolete commits in parallel.
- **Uncached builds & 90-day artifact bloat:** Missing `setup-*` caches, `npm install` instead of `npm ci`, missing Docker GHA layer cache, and default 90-day artifact storage slow down every PR.
- **Runaway Claude Action loops:** Unbounded `anthropics/claude-code-action` workflows missing `--max-turns`, `concurrency`, path filters, or modern `claude-sonnet-5-6` / `claude-opus-5-6` routing burn both runner minutes and Claude quota.

**Real verified benchmark on [`demo/sample-repo`](demo/sample-repo) (`ci.yml` + `claude-review.yml`):**
- **Before `--fix`:** `25/100 (Grade F)` — 21 findings (`1 error, 18 warnings, 2 info`), 17 auto-fixable, `~820 min/mo` estimated waste risk
- **After `action-trim --fix`:** **`90/100 (Grade A)`** (`+65 pts`, **F → A**) — 17 safe comment-preserving patches applied, `~230 min/mo` (`-590 min/mo`), 100% idempotent (0 changes on 2nd run)

---

## Quick Start

> **Downloaded as a ZIP or opening in Claude Code / Cursor / Codex / Antigravity?** Start with [`START_HERE.md`](START_HERE.md) or type **`/start`** (or *"help me get started"*) for an interactive guided tour tailored to your own repos!

### 1. Audit & Auto-Fix Locally (no install required)
```bash
# Audit workflows in <50ms
uvx action-trim .

# Preview comment-preserving unified diff
uvx action-trim . --diff

# Apply safe auto-fixes in place (12 of 17 rules auto-fixable)
uvx action-trim . --fix

# Step-by-step interactive terminal approval wizard [y/n/a/q]
uvx action-trim . --interactive
```

### 2. Launch the Interactive Web Studio (`action-trim studio`)
```bash
# Start local live Studio workbench (127.0.0.1:8765, zero deps)
uvx action-trim studio .

# Or generate a standalone offline HTML Studio and open in browser
uvx action-trim . --open
```
Features a clean, bright warm-editorial Light theme (plus a Dark Mode toggle), **per-finding interactive checkboxes** that recalculate the SVG Health Ring (`F → A`) and **Side-by-Side Before vs. After YAML** live, one-click **Copy / Download Fixed YAML**, **Apply to Disk** (with path-traversal protection), **Paste Any Workflow YAML** live auditing (`POST /api/audit`), an interactive **Monthly CI Savings Calculator**, and the **Supercharge Claude & Multi-Agent Swarms** panel.

### 3. Supercharge Claude Code & Multi-Agent Swarms (Dec 2026 Models)
```bash
# Install <20ms PostToolUse (Edit|Write) hook + /optimize-ci, /ci-roast, /swarm-planner & /pr-budget
uvx action-trim claude-setup .

# Emit an ~87% token-compressed brief (~410 vs ~3,199 tokens on sample-repo)
uvx action-trim . --format claude

# Install the Multi-Agent Swarm Kit (Opus 5.6 / Sonnet 5.6 / Haiku 5.5 / Fable 5.2)
uvx action-trim swarm-init .

# Generate a README CI Efficiency SVG badge & Before→After shareable Scorecard SVG
uvx action-trim badge . --out demo/ci-badge.svg --card demo/ci-scorecard.svg
```
- **`action-trim claude-setup`** merges a deterministic `<20ms` `PostToolUse` hook into `.claude/settings.json` (preserving existing settings) and installs 4 slash modes/skills:
  - `/optimize-ci` — 1-turn deterministic workflow optimization using `--format claude`
  - `/ci-roast` — sharp, entertaining executive roast of any repo's GitHub Actions & Claude workflows + 1-command fix
  - `/swarm-planner` — splits any feature into a tiered `claude-opus-5-6` / `claude-sonnet-5-6` / `claude-haiku-5-5` swarm plan (`~61%` cheaper than all-Opus)
  - `/pr-budget` — estimates GitHub Actions minutes, CO₂, and Claude 5.6 tokens before opening a PR
- **`--format claude`** strips verbose tables/YAML down to `LINE|SEV|RULE|MODE|ACTION`, cutting prompt tokens by **~87%** so Claude Opus 5.6 / Sonnet 5.6 fixes remaining manual findings in 1 turn instead of 4–5.
- **`action-trim swarm-init`** writes `.claude/swarm-models.json`, `.claude/skills/swarm-ci/SKILL.md`, and ready-to-use `ci-verifier` (`claude-opus-5-6`) & `ci-triage` (`claude-haiku-5-5`) subagents — cutting 5-worker swarm API spend by **~61%** (`$313.80/mo`) and CI stampede minutes by **~72%** (`2,300 min/mo`).
- **`action-trim badge`** generates zero-dependency retina SVG badges (`CI Efficiency | A+ 100/100`) and warm-editorial Before→After Scorecard SVGs (including `g CO₂/mo` saved) with ready-to-paste `README.md` Markdown!

See [`docs/CLAUDE_MODELS_AND_WORKFLOWS.md`](docs/CLAUDE_MODELS_AND_WORKFLOWS.md) and [`docs/SWARM_WITH_NEW_MODELS.md`](docs/SWARM_WITH_NEW_MODELS.md) for the verified late-2026 Anthropic model routing tables and workflow patterns.

### Run from source (zero dependencies, Python 3.9+)
```bash
PYTHONPATH=src python3 -m action_trim studio demo/sample-repo
```

---

## Use as a GitHub Action (< 0.2s startup!)

Because `action-trim` uses **zero third-party runtime dependencies**, this composite action runs directly on pre-installed Python 3 with no `pip install` or Docker build wait:

```yaml
name: CI Efficiency Audit
on:
  pull_request:
    paths:
      - ".github/workflows/**"

permissions:
  contents: read

concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true

jobs:
  action-trim:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@v4
      - uses: AiJere23/action-trim@v1
        with:
          fail-on: error
          github-summary: "true"
```

### Upload SARIF to GitHub Code Scanning
```yaml
      - uses: AiJere23/action-trim@v1
        with:
          format: sarif
          output: action-trim.sarif
          fail-on: none
      - uses: github/codeql-action/upload-sarif@v3
        with:
          sarif_file: action-trim.sarif
```

---

## Built-In Rules (17 Rules — 12 Auto-Fixable)

### Core GitHub Actions Efficiency Rules (`AT001`–`AT012`)

| Rule | Slug | Severity | Category | Auto-Fix | What It Catches |
| --- | --- | --- | --- | :---: | --- |
| `AT001` | `missing-concurrency` | Warning | Cost | ✅ | PR/branch workflows missing `concurrency.cancel-in-progress: true` (skips deploy/release workflows) |
| `AT002` | `missing-timeout` | Warning | Reliability | ✅ | Jobs missing `timeout-minutes` (prevents 360-minute zombie runs) |
| `AT003` | `missing-setup-cache` | Warning | Speed | ✅ | `setup-node` / `setup-python` / `setup-go` / `setup-java` missing built-in `cache:` (auto-detects lockfiles) |
| `AT004` | `duplicate-push-pr-trigger` | Error | Cost | — | Unrestricted `push` + `pull_request` causing 2x duplicate CI runs on every PR push |
| `AT005` | `missing-paths-ignore` | Info | Cost | — | Code CI running needlessly on `**.md` / docs-only changes |
| `AT006` | `missing-permissions` | Warning | Security | ✅ | Workflows missing explicit least-privilege `permissions:` block |
| `AT007` | `unnecessary-full-history` | Info | Speed | ✅ | `actions/checkout` with `fetch-depth: 0` when no step uses git history (removes `fetch-depth: 0` & empty `with:`) |
| `AT008` | `expensive-matrix-no-fail-fast` | Warning | Cost | — | Matrix jobs with `fail-fast: false` on 2x–10x billed macOS/Windows runners |
| `AT009` | `npm-install-in-ci` | Warning | Speed | ✅ | Replaces `npm install` / `npm i` with faster, deterministic `npm ci` |
| `AT010` | `missing-artifact-retention` | Warning | Cost | ✅ | `actions/upload-artifact` omitting `retention-days` (inserts `retention-days: 7` vs 90-day paid default) |
| `AT011` | `outdated-action-major` | Warning | Reliability | ✅ | Upgrades outdated official `actions/*` majors (`checkout@v3` → `@v4`, `setup-node@v3` → `@v4`, `upload-artifact@v3` → `@v4`, etc.) |
| `AT012` | `docker-missing-gha-cache` | Warning | Speed | ✅ | `docker/build-push-action` missing `cache-from: type=gha` and `cache-to: type=gha,mode=max` |

### Claude Code & AI Workflow Quota Rules (`AT013`–`AT016`)

| Rule | Slug | Severity | Category | Auto-Fix | What It Catches |
| --- | --- | --- | --- | :---: | --- |
| `AT013` | `claude-action-missing-max-turns` | Warning | Cost | ✅ | `anthropics/claude-code-action` missing `--max-turns` (v1 `claude_args`) or legacy `max_turns` — stops runaway loops |
| `AT014` | `claude-action-missing-concurrency` | Warning | Cost | ✅ | Claude workflows missing PR/issue-scoped `concurrency.cancel-in-progress: true` — stops overlapping Claude runs |
| `AT015` | `claude-action-unscoped-trigger` | Warning | Cost | — | Claude workflows firing on unscoped `push`/`pull_request` without `paths-ignore` or `@claude` comment triggers |
| `AT016` | `claude-model-routing` | Warning | Cost | ✅ | Upgrades deprecated Claude model IDs (`claude-3-5-sonnet-*`, `claude-3-opus-*`, etc.) to `claude-sonnet-5-6` / `claude-opus-5-6` / `claude-haiku-5-5` |

### Additional cache rules

| Rule | Slug | Severity | Category | Auto-Fix | What It Catches |
| --- | --- | --- | --- | :---: | --- |
| `AT018` | `cache-missing-restore-keys` | Warning | Speed | — | Hash-keyed `actions/cache@v4` in CI without a fallback; skips explicit exact-only/lookup-only and deploy cases |

A fallback is optional: only use one for caches safe to refresh, not exact-match artifacts. The rule does not construct a fallback automatically.

Run `action-trim --list-rules` to view all 17 active rules in your terminal.

---

## CLI Reference

```text
action-trim [path] [options]

Subcommands:
  action-trim studio [path] [--port 8765] [--no-open]   Launch live local Web Studio (127.0.0.1)
  action-trim claude-setup [path]                       Install <20ms Claude Code hook & /optimize-ci skill
  action-trim swarm-init [path]                         Install Multi-Agent Claude 5.x Swarm Kit

Options:
  --fix                                           Apply safe, comment-preserving optimizations in place
  -i, --interactive                               Interactive terminal wizard [y/n/a/q] with inline diffs
  --diff                                          Preview unified diff of auto-fixes without modifying files
  --format {pretty,json,sarif,markdown,html,claude}  Output format (default: pretty)
  --open                                          Generate standalone HTML Studio & open in browser
  --fail-on {none,error,warning,info}             Minimum severity for non-zero exit (default: error)
  --ignore RULE_ID                                Ignore rule ID or slug (repeatable or comma-separated)
  --output PATH                                   Write formatted output to file
  --github-summary                                Append Markdown report to $GITHUB_STEP_SUMMARY
  --no-color                                      Disable ANSI colors
  --list-rules                                    List all 17 built-in rules
  --version                                       Show version
```

---

## Demo Assets

- [`demo/action-trim-studio.html`](demo/action-trim-studio.html) — Pre-generated offline interactive Studio snapshot of `demo/sample-repo` (`25/100 F` → `90/100 A`)
- [`demo/action-trim-demo.mp4`](demo/action-trim-demo.mp4) — Full HD (1920×1080 @ 30fps) warm-editorial showcase video generated from live CLI data via [`demo/build_demo_video.py`](demo/build_demo_video.py)

---

## Contributing (Add a Rule in 1 File!)

We designed `action-trim` so adding a new CI efficiency rule takes **one self-contained file** under `src/action_trim/rules/` plus a unit test.

Check out our [`good first issue`](https://github.com/AiJere23/action-trim/labels/good%20first%20issue) queue and read [CONTRIBUTING.md](CONTRIBUTING.md) to get started in 5 minutes!

## License

[MIT](LICENSE)
