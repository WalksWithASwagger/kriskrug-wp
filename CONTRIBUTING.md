# Contributing to kriskrug-wp

Thank you for your interest in contributing to the [kriskrug.co](https://kriskrug.co/) operations repo. We welcome both human contributors and AI-assisted contributions.

**If you're an AI agent, read [`AGENTS.md`](AGENTS.md) and [`docs/current-state/README.md`](docs/current-state/README.md) first to understand the two-track operating model.**

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How to Contribute](#how-to-contribute)
- [Issue Guidelines](#issue-guidelines)
- [Pull Request Process](#pull-request-process)
- [Coding Standards](#coding-standards)
- [Voice Gate](#voice-gate)
- [Agent Sessions](#agent-sessions-current-model)

## Code of Conduct

By participating in this project, you agree to keep this a respectful, inclusive, and collaborative place to work. This is the operations repo for Kris Krug's personal site; treat it and the people around it with care.

### Our Standards

- Be respectful and inclusive
- Welcome diverse perspectives
- Focus on constructive feedback
- Respect privacy and confidentiality
- Follow WordPress and open-source best practices

## How to Contribute

### Secrets / Varlock (local + Cloud)

Do **not** commit plaintext secrets. This repo's contract is [`.env.schema`](.env.schema). Load values with Varlock (`varlock load`, `varlock run`, or `make varlock-run`). Do not use 1Password `op://` references, `op read`, or vault steps here.

1. Install Varlock: `curl -sSfL https://varlock.dev/install.sh | sh -s` and put `~/.config/varlock/bin` on `PATH`
2. Read [`docs/current-state/VARLOCK-ROLLOUT-2026-07-16.md`](docs/current-state/VARLOCK-ROLLOUT-2026-07-16.md). The personal secrets runbook lives in kk-kb `docs/AGENT-SECRETS-VARLOCK.md` if you have that repo.
3. Put real values only in the user-managed files imported by `.env.schema`. Never put them in git.
4. `make env-check` (soft-OK without secrets)
5. Prefer `make varlock-run CMD='make status-readonly'` or `varlock run --inject vars -- …`. Do not copy secrets into `scripts/notion-to-wp/.env`.
6. Cursor Cloud needs the **same** values injected as Cloud secrets. Laptop Varlock does not reach remote agents.

### Reporting Issues

1. **Search existing issues** first to avoid duplicates
2. **Use issue templates** for bugs, features, or accessibility concerns
3. **Provide details**: Clear description, steps to reproduce, expected vs actual behavior
4. **Add labels**: Help us categorize your issue appropriately

### Suggesting Enhancements

- Open a feature request using the feature template
- Describe the problem you're solving
- Explain your proposed solution
- Consider accessibility, performance, and SEO implications

### Code Contributions

1. **Fork the repository**
2. **Create a lane-scoped branch from `main`**: `fix/issue-456-bug-name`, `docs/issue-101-update-readme`, or an agent-lane branch like `codex/...` or `cursor/...` (see [Branch Naming](#branch-naming))
3. **Make your changes** following our coding standards
4. **Test thoroughly** - all tests must pass
5. **Submit a pull request** using our PR template

No direct pushes to `main`: every change goes through a branch and a PR, including content, docs and GitHub web uploads. Which PRs an agent may merge and which need KK's go-ahead is set once, in the [merge-lane table in `AGENTS.md`](AGENTS.md#merge-lanes).

## Issue Guidelines

### Creating Quality Issues

**Good Issue:**
```
Title: Contact form submission fails on mobile devices

Description:
The contact form does not submit on mobile Safari.

Steps to Reproduce:
1. Visit kriskrug.co on iPhone (iOS 16)
2. Navigate to contact form
3. Fill out all fields
4. Tap Submit button
5. Nothing happens

Expected: Form submits and shows confirmation
Actual: No response, no error message

Environment:
- Browser: Mobile Safari 16.3
- Device: iPhone 13
- URL: https://kriskrug.co/#contact

Labels: bug, priority:high, mobile
```

### Issue Labels

- **bug** - Something is broken
- **enhancement** - New feature or improvement
- **accessibility** - A11y and WCAG compliance
- **performance** - Speed and optimization
- **seo** - Search engine optimization
- **content** - Content or UX improvements
- **documentation** - Docs need updates
- **auto-implement** - Historical automation-intent label; the `agent-pr-generator` workflow was deleted 2026-08-23 and nothing triggers on it
- **needs-human-review** - Requires human attention
- **priority:high** - Urgent issue
- **priority:medium** - Important but not urgent
- **priority:low** - Nice to have

## Pull Request Process

### Before Submitting

- [ ] Run `composer install` once, then `make verify` before opening a PR with code changes
- [ ] Run `make ruff-changed BASE_REF=origin/main` if the PR changes Python
- [ ] Changes are documented in PR description
- [ ] Issue is linked (use `Fixes #123` or `Closes #456`)
- [ ] Commit messages are clear and descriptive
- [ ] Run `make voice-check` if you touched payload copy or theme templates (see [Voice Gate](#voice-gate))
- [ ] If you changed content via the Notion → WP publisher, you ran with `--dry-run` first and confirmed the slug-based idempotency match (see [`docs/current-state/INCIDENT-2026-05-15-overwritten-post.md`](docs/current-state/INCIDENT-2026-05-15-overwritten-post.md))

### PR Template

Your PR should include:

1. **Summary** - What does this PR do?
2. **Issue Reference** - `Fixes #123`
3. **Changes** - List of modifications
4. **Testing** - How to test your changes
5. **Screenshots** - For UI/UX changes
6. **Checklist** - Tests, linting, docs completed

### Review Process

1. Confirm **`Test PR / summary` is green**.
2. Confirm the branch is **up to date with `main`**.
3. Find the PR's lane in the [merge-lane table](AGENTS.md#merge-lanes); it decides whether an agent may merge or KK must give the go-ahead.
4. A merge never authorizes a deploy. Every live WordPress write or deploy needs KK's explicit approval, separately.

The root [`CHANGELOG.md`](CHANGELOG.md) is maintained from merged PR titles. Do not edit it per PR; the weekly roadmap reset refreshes it with `make changelog SINCE=YYYY-MM-DD`, so write PR titles you would want to read there.

> The older GitHub Actions agent swarm is gone (`agent-pr-generator.yml` deleted 2026-08-23). `test-pr.yml` and `backlog-reconcile.yml` are the active repo workflows. Auto-Triage Issues and Marquee Weekly Scan, both manually disabled, were deleted on 2026-11-12 with the swarm's agent definitions and state records (#1220); do not recreate them or change workflow settings.

## Coding Standards

### WordPress PHP Standards

We follow [WordPress Coding Standards](https://developer.wordpress.org/coding-standards/wordpress-coding-standards/):

Use the repo-owned PHPCS/WPCS setup rather than global standards:

```bash
composer install
make validate
```

The default ruleset is intentionally focused on high-signal WordPress security checks for production PHP. Do not broaden it to full formatting cleanup without a dedicated refactor PR.

### Key Requirements

**Security:**
- Sanitize all inputs (`sanitize_text_field()`, `esc_url()`, etc.)
- Escape all outputs (`esc_html()`, `esc_attr()`, etc.)
- Use nonces for forms (`wp_nonce_field()`, `wp_verify_nonce()`)
- Use prepared statements for database queries

**Documentation:**
- All functions must have PHPDoc comments
- Include `@param`, `@return`, `@since` tags
- Document complex logic with inline comments

**Naming Conventions:**
- Functions: `prefix_function_name()`
- Classes: `Prefix_Class_Name`
- Variables: `$variable_name`
- Constants: `PREFIX_CONSTANT_NAME`

### JavaScript Standards

- Use ES6+ syntax where supported
- Follow WordPress JavaScript Coding Standards
- Include JSDoc comments for functions
- Use meaningful variable and function names

### Accessibility Standards

- Meet WCAG 2.1 AA compliance
- Test with keyboard navigation
- Verify screen reader compatibility
- Ensure proper color contrast (4.5:1 minimum)
- Use semantic HTML5 elements
- Include alt text for images

## Agent Sessions (current model)

Day-to-day work happens through Claude Code / Cursor agent sessions, not via the dormant GitHub Actions agent swarm. Two modes:

- **Publisher mode (Track A):** Notion → kriskrug.co publishing, content enrichment, schema/SEO tweaks. Branches from `main`.
- **Architect mode (Track B):** Aurora theme maintenance. Start from `main` on a lane-scoped `codex/...` branch.

See [`docs/current-state/TWO-TRACK-MODEL.md`](docs/current-state/TWO-TRACK-MODEL.md) for the decision rule.

**Safety rules every agent must follow** (post 2026-05-15 incident):
- Establish a rollback path before destructive operations; use snapshots, dry-runs, and a full backup when the blast radius justifies it
- Slug-based idempotency for the Notion → WP connector (never PATCH without verified target)
- Theme file changes happen in focused Track B PR branches from `main`; do not mix them with Track A content publishing changes.

## Development Workflow

### Local Setup

There is no local app server to boot. The live site runs on Pagely and is not file-synced here. Local work means running the CLI tools and the validation gates below.

CI runs the gates on PHP 8.2 and Python 3.12. JavaScript syntax and the WordPress Playground browser job both use Node 24. The browser-test setup below lists the required Node and npm versions. The Aurora theme declares a minimum of PHP 8.0 in [`theme/kk-aurora/style.css`](theme/kk-aurora/style.css). You don't need exact version matches locally, but if a gate behaves differently than CI, check your runtime versions first.

Two requirement files, one canonical test environment. Root [`requirements-test.txt`](requirements-test.txt) **is the canonical Python test env** — CI installs it, and it is the only file that satisfies `make python-test` and `make ruff-changed` (it is the runtime deps plus `pytest` and Ruff). [`scripts/notion-to-wp/requirements.txt`](scripts/notion-to-wp/requirements.txt) is **runtime-only**: it exists so several `Makefile` targets can call `scripts/notion-to-wp/.venv/bin/python` directly, and installing only it leaves you unable to run that package's test suites. Install the root file when you want to run tests, including the `scripts/notion-to-wp/tests` suites.

```bash
# Clone repository
git clone https://github.com/WalksWithASwagger/kriskrug-wp.git
cd kriskrug-wp

# Full Python test gate (repo root) — canonical test env
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-test.txt
make python-test PYTHON=python
make ruff-changed BASE_REF=origin/main PYTHON=python

# Notion → WP publisher (its own venv; several Makefile targets call it directly)
# Runtime-only. Add -r ../../requirements-test.txt if you also want to run tests from this venv.
cd scripts/notion-to-wp
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cd ../..
# Then see scripts/notion-to-wp/README.md for env vars + dry-run usage

# WordPress PHP validation
composer install
make verify
```

> `vendor/` is local-only and ignored. The repo owns `composer.json`, `composer.lock`, and `phpcs.xml.dist` so local and CI validation use the same PHPCS/WPCS baseline.

### Branch Naming

All work branches from current `main`, one lane per branch. Agent sessions use their lane prefix so it is obvious which tool owns the branch:

- Agent lanes: `codex/short-description`, `cursor/short-description`, `claude/issue-123-short-description`
- Bug fix: `fix/issue-456-bug-name`
- Documentation: `docs/issue-101-update-readme`
- Feature: `feature/issue-123-description`

Keep one issue per branch and don't mix Track A content changes with Track B theme changes in the same branch.

### Commit Messages

Use `<area>: <short imperative>`, one concern per commit (see [`AGENTS.md`](AGENTS.md)):

```
Good:
- "fix: validate the contact form on mobile devices"
- "feat: cache API responses using transients"
- "docs: update the navigation accessibility notes"

Bad:
- "fix bug"
- "updates"
- "changes"
```

## Voice Gate

`make voice-check` is the machine gate on the copy rules that are mechanically
decidable (#747). It is a grep-class check in `scripts/voice_check.py`, not a
voice-similarity scorer, and it never needs network or credentials.

**What it flags**

| Rule id | What it catches |
|---|---|
| `em-dash` | U+2014 in user-visible copy |
| `slop:delve`, `slop:tapestry`, `slop:testament`, `slop:nestled`, `slop:in-a-world` | the small hard-rule slop lexicon |

**What it scans**

- **Payload copy**: `content/drafts/**/{post.md,post.html,post-body.html,copy.md}`.
  The glob is narrow on purpose. Voice-audit reports, dash ledgers, and
  remediation READMEs in the same tree legitimately *discuss* em dashes and are
  out of scope by construction.
- **Source-pack page copy** in `content/source-packs/*/wp-payloads/*.html`
  and `content/source-packs/*/wp-payloads/topic-hubs/*.html` (#1392).
  These HTML files supply WordPress page replacements.
- **Theme chrome**: `theme/kk-aurora/{templates,parts,patterns}` plus
  `theme/kk-aurora/functions.php`. HTML, CSS, and PHP comments are blanked
  before matching because a dash in a comment never reaches a reader. The root
  `functions.php` is included because #756 confirmed that its
  `document_title_separator` filter owns the sitewide fallback `<title>` dash.

**Writing *about* a dash.** Do not reach for a waiver. Write the character as
the literal token `{EMDASH}`, the convention set by
[`content/drafts/archive/2026-08-02-emdash-remediation/dash-ledger.md`](content/drafts/archive/2026-08-02-emdash-remediation/dash-ledger.md).
That lets a ledger quote its originals without carrying them.

**Live verification.** The fallback `<title>` source is tracked in Aurora, but
production can drift from the repo. After a theme deploy, pipe a public readback
through the same rules:

```bash
curl -s https://kriskrug.co/ | grep -o '<title>[^<]*</title>' | python3 scripts/voice_check.py -
```

**Waivers.** `.voice-waivers.json` records an owning issue, reason, rules, and
the exact SHA-256 of each grandfathered file. Add one only for quoted source
material, a banned-words list that must name the words, or a pre-gate artifact
owned by another issue. Any file edit changes its digest and invalidates the
waiver, so new hits fail instead of hiding under an old exemption. Removing all
hits passes even if a parallel PR still carries the now-unused waiver entry.

**CI.** The `voice-gate` job in `test-pr.yml` runs on PRs that touch payload
copy, theme templates/parts/patterns, `theme/kk-aurora/functions.php`, or the
gate's own files. It scans the whole scope against the exact baselines.

**The fuller local pass.** CI deliberately checks hard rules only. The real
checker (crystal facets, anti-glossary, similarity scoring) lives outside this
repo and stays a manual local deep pass:

```bash
python3 ~/Code/kk-voice/scripts/voicecheck.py <file>
```

`make voice-check` prints that reminder on every run. Nothing in CI requires
`~/Code/kk-voice` to exist.

## Testing

This repo has focused automated tests for the Notion publisher safety guards, operational scripts, plugin and theme smoke, docs-truth, and a disposable WordPress fixture for the practice plugin. [What CI runs](#what-ci-runs) says which of them run on a pull request and when. Production WordPress still needs manual validation.

Automated tests:

- `make python-test` (every Python suite through pytest; for one suite, `python3 -m pytest scripts/notion-to-wp/tests -v`)
- `make test` (local: Python suites, JavaScript syntax, plugin and theme smoke. CI splits these into separate jobs, and plugin and theme smoke both run on every pull request)
- `make validate` (runs the focused WordPress PHP security ruleset)
- `make verify` (runs the standard local gate: `test` + `docs-truth-check` + `validate`)
- `make ruff-changed BASE_REF=origin/main` (checks the isolated E4/E7/E9/F Ruff baseline only on Python files changed from the selected base; CI runs the same ratchet)
- `make voice-check` (hard-rule copy gate; see [Voice Gate](#voice-gate))
- `make docs-truth-check` (blocks known-bad current-state claims)

### What CI runs

[`.github/workflows/test-pr.yml`](.github/workflows/test-pr.yml) runs on pull requests and on pushes to `main`. A push to `main` runs every job; on a pull request the conditional jobs run only when their trigger matches a changed file.

| Job | Runs when | What it runs |
|---|---|---|
| `validate` | Always | Sorts changed files into the triggers below; warns when the PR body links no issue |
| `python-tests` | Always | `scripts/ruff_changed.py` on changed Python files (same as `make ruff-changed`), then `make python-test` |
| `large-file-check` | Always | `scripts/check_large_files.py` against the merge base on a PR, or the previous `main` commit on a push (same as `make large-file-check`); see [Large files and media](#large-files-and-media) |
| `javascript-validation` | Always | `make javascript-syntax` |
| `theme-smoke` | Always | `make theme-smoke` |
| `plugin-smoke` | Always | `make plugin-smoke` |
| `practice-browser` | Always | `make practice-browser-test`, then `make events-browser-test` |
| `php-validation` | A `.php` file, a theme `style.css`, `phpcs.xml.dist`, `composer.json`/`composer.lock`, or the PHP gate scripts changed | `make validate` (PHP lint, the WordPress security sniffs, and PHPCompatibilityWP: 8.1+ for code without a header, and each theme and plugin at its own `Requires PHP`), then `make snippet-smoke` |
| `css-ratchet` | A `.css` file changed | `scripts/css_inventory.py --check` against the merge base (same as `make css-inventory-check`) |
| `voice-gate` | Payload copy, theme templates/parts/patterns, `theme/kk-aurora/functions.php`, `Makefile`, or the gate's own files changed | `make voice-check` |
| `docs-truth-check` | Markdown, `docs/`, `Makefile`, `.env.schema`, `.github/ISSUE_TEMPLATE/`, or `scripts/docs_truth_check.py` changed | `python3 scripts/docs_truth_check.py` |
| `security-scan` | A Composer, npm, or `requirements*.txt` manifest changed | Trivy filesystem scan; advisory, SARIF upload may fail without failing the job |
| `summary` | Always | Fails when any job above failed or was cancelled. This is the required `Test PR / summary` check |

CI does not run `make practice-preview`, the `visual-*` pixel gate, or any target that reads the live site (`make status-readonly`, `make wp7-smoke`, `make check-live-parity` and the other audits). Run those locally when a change needs them.

### Large files and media

`large-file-check` fails a pull request, or a push to `main`, that adds:

- any file over 5 MB (5,242,880 bytes), wherever it lives, or
- any image, video or audio file outside the allowlist: `theme/kk-aurora/assets/` (images the theme ships), `plugins/kk-practice/tests/` (the practice fixture image) and `scripts/events_page/heroes/` (Events heroes the catalog and renderer read).

Only blobs new to the repository count. Files already on `main`, deletions, and moves or copies of existing files pass. Replacing an existing file with new content counts as new. The threshold, the media extensions and the allowlist live in [`scripts/check_large_files.py`](scripts/check_large_files.py).

Photos, video, audio and other large media belong in the WordPress media library, or in the private knowledge-base repo when they are source material. Widening the allowlist means adding a directory to `ALLOWED_MEDIA_PREFIXES` in a reviewed PR that says why. Untracking a file later does not shrink history; only keeping new media out does.

Check a branch before pushing:

```bash
make large-file-check BASE_REF=origin/main
```

### Practice preview, contracts, and browser fixture

These targets exercise `plugins/kk-practice/` in a disposable WordPress Playground fixture. They are not production verification, not the Aurora pixel gate, and not a substitute for consented human review. See [`plugins/kk-practice/README.md`](plugins/kk-practice/README.md) for the privacy boundary and exact assertions.

| Target | What it does | Needs |
|---|---|---|
| `make practice-test` | PHP smoke, `node --check` on the two practice scripts, and source-contract checks | PHP, Node |
| `make practice-preview` | Starts a disposable WordPress / PHP 8.2 / Aurora SQLite/WASM fixture and prints the fixture URLs. The WordPress version is pinned once, in `scripts/tests/playground-wordpress.mjs` | Node 24 + npm 11, `npm ci --ignore-scripts`, internet for Playground runtime files |
| `make practice-browser-test` | Runs `practice-test`, then Playwright Chromium against that fixture | The preview stack plus a Chromium install |

Setup from the repository root:

```bash
npm ci --ignore-scripts
export PLAYWRIGHT_BROWSERS_PATH="$PWD/node_modules/.cache/practice-browsers"
node node_modules/playwright/cli.js install chromium
make practice-test
make practice-preview          # optional manual fixture; Ctrl-C to stop
make practice-browser-test
```

Runtime split (do not collapse these):

- JavaScript syntax (`make javascript-syntax`) uses Node 24 in CI.
- The locked Playground toolchain requires Node >=24.18.0 and npm >=11.16.0. See the `@php-wasm/node` engines in [package-lock.json](package-lock.json) when updating dependencies. CI's `practice-browser` job uses Node 24. A reviewed local run used Node 24.21.0 and npm 11.19.0.
- `PRACTICE_CHROME` can point at a local Chrome executable. CI installs pinned Playwright Chromium into `PLAYWRIGHT_BROWSERS_PATH` (`/tmp/kk-practice-browsers` on the runner).
- A failed Playground download is unavailable setup, not a passing test. Green fixture results do not prove live Pagely, production plugins, or CDN/cache behavior.

Manual validation:

- **Content publishing:** dry-run the connector first (`--dry-run`), eyeball the rendered post on staging or with the WP REST API, then publish for real.
- **PHP snippets in `fixes/`:** paste into Code Snippets on prod, save as inactive, toggle on, watch Query Monitor / front-end behavior.
- **Aurora theme (Track B):** production is Pagely-hosted; Cloudways staging was planned and never used as the default path (see AGENTS.md historical notes). Prefer Local by Flywheel / public smoke / package-then-upload when rendered proof is needed, then render every post type (Make Culture and Your Taste are the stress tests per [`TWO-TRACK-MODEL.md`](docs/current-state/TWO-TRACK-MODEL.md)).

## Getting Help

- **Questions?** Open an issue with the `question` label
- **Stuck?** Check existing issues and PRs for similar problems
- **General inquiries?** Visit [kriskrug.co](https://kriskrug.co/)

## Recognition

Contributors are credited in PR descriptions.

Thanks for helping keep kriskrug.co healthy.

---

**Remember**: Quality over quantity. Well-tested, accessible, secure code is more valuable than rushing features.
