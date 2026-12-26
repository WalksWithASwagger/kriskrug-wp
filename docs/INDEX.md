# Documentation Index

Navigation for everything in this repo. Entries are grouped by what they're for, not by file path.

> **Agents start here:** [`/AGENTS.md`](../AGENTS.md) — then come back to this index.

---

## 🟢 Principles

| File | What it covers |
|---|---|
| [`PRODUCT.md`](PRODUCT.md) | Who the site is for, what it refuses to do, and how to settle a trade-off |
| [`DESIGN.md`](DESIGN.md) | Where the theme's real values live, and the design and accessibility principles |
| [`SECURITY.md`](SECURITY.md) | How to report a problem, the threat model, and rules for agents |

---

## 🟢 Current State And Dated Evidence

Start with the [November 12 roadmap](current-state/ROADMAP-2026-11-12.md), the declared baseline and a fresh `make status-readonly` run. The [maintenance report](current-state/reports/repo-maintenance-2026-11-11.md) records this reset. Use `make morning-truth` only for an ignored local copy.

| File | What it covers |
|---|---|
| [`current-state/ROADMAP-2026-11-12.md`](current-state/ROADMAP-2026-11-12.md) | Current direction, priority themes, owners and completion gates through March 2027 |
| [`current-state/archive/ROADMAP-2026-11-11.md`](current-state/archive/ROADMAP-2026-11-11.md) | Historical November 11 queue, superseded on 2026-11-12 |
| [`current-state/archive/WEEK-PLAN-2026-09-28.md`](current-state/archive/WEEK-PLAN-2026-09-28.md) | Historical September 28–October 4 priorities and maintenance receipt |
| [`current-state/README.md`](current-state/README.md) | Index; front door pointers |
| [`current-state/CURRENT-STATE-2026-11-20.md`](current-state/CURRENT-STATE-2026-11-20.md) | Declared snapshot for drift checks; compare its dated values with `make status-readonly` |
| [`current-state/WORK-PLAN-2026-09-09.md`](current-state/WORK-PLAN-2026-09-09.md) | Retained live-lane safety procedures; September queue is historical and #834 is complete |
| [`current-state/MASTER-PLAN-2026-07-30.md`](current-state/MASTER-PLAN-2026-07-30.md) | Historical hygiene plan; use the November roadmap for remaining work |
| [`current-state/TWO-TRACK-MODEL.md`](current-state/TWO-TRACK-MODEL.md) | Active Track A / Track B decision rule |
| [`current-state/ACCESS_CHANNELS.md`](current-state/ACCESS_CHANNELS.md) | Varlock, REST, browser, GitHub, and SFTP access — dated channel inventory, re-verify before use |
| [`current-state/BACKUP_PLAN.md`](current-state/BACKUP_PLAN.md) | The four pieces of a real WP backup and how to get them |
| [`current-state/RELEASE-SHEET-2027-01.md`](current-state/RELEASE-SHEET-2027-01.md) | One ordered sheet for the kriskrug.co changes merged by December 26, 2026 but not recorded as live. Each step needs its own yes |
| [`current-state/ROLLBACK_PLAYBOOK.md`](current-state/ROLLBACK_PLAYBOOK.md) | Order of operations if a prod change breaks |
| [`current-state/AURORA-STYLESHEET-REBUILD-PLAN.md`](current-state/AURORA-STYLESHEET-REBUILD-PLAN.md) | Path A stylesheet rebuild plan of record (#423) |
| [`current-state/SEO-INDEXING-RUNBOOK.md`](current-state/SEO-INDEXING-RUNBOOK.md) | Indexing/distribution checklist |
| [`current-state/templates/owned-distribution-backlink-checklist.md`](current-state/templates/owned-distribution-backlink-checklist.md) | Per-article owned-distribution + backlink checklist (#1026) |
| [`current-state/CRAWL-WASTE-AUTHORITY-HUB-2026-09-20.md`](current-state/CRAWL-WASTE-AUTHORITY-HUB-2026-09-20.md) | #1025 crawl-waste + authority-hub policy (robots/sitemap/noindex; no live apply) |
| [`current-state/SECURITY-HEADERS-PHASE-1-APPLY-RUNBOOK.md`](current-state/SECURITY-HEADERS-PHASE-1-APPLY-RUNBOOK.md) | #1001 phase-1 nosniff + Referrer-Policy apply runbook (Pagely ARES; no live change) |
| [`current-state/reports/`](current-state/reports/) | Explicit durable `make morning-truth-checkpoint` outputs; consult the checkpoint relevant to the release, incident, decision, or handoff |
| [`current-state/archive/`](current-state/archive/) | Superseded plans and closeouts from May through August 2026 (#549); historical evidence, not guidance |
| [`archive/audits/`](archive/audits/) | Historical: September 2026 stale-docs/code scouts (Wave 1 [`stale-2026-09-21.md`](archive/audits/stale-2026-09-21.md), Wave 3 [`stale-2026-09-22.md`](archive/audits/stale-2026-09-22.md), Wave 5 [`stale-2026-09-23.md`](archive/audits/stale-2026-09-23.md)). Archived 2026-12-08; find-only inventories, not an apply queue |
| [`current-state/archive/AURORA-MOTION-GOVERNANCE-2026-05-20.md`](current-state/archive/AURORA-MOTION-GOVERNANCE-2026-05-20.md) | Historical: May 2026 motion budget and QA rules; its "do not edit `theme/kk-aurora/` from main" rule is superseded by `AGENTS.md` |
| [`current-state/archive/TOMORROW-ROADMAP-2026-05-20.md`](current-state/archive/TOMORROW-ROADMAP-2026-05-20.md) | Historical next-session roadmap after rewrite recovery and branch/worktree cleanup |
| [`current-state/archive/WORK-PLAN-2026-05-20.md`](current-state/archive/WORK-PLAN-2026-05-20.md) | Historical execution plan after Wave 3 completion and Track B QA setup |
| [`current-state/archive/NEXT-ROUND-WORK-2026-05-19.md`](current-state/archive/NEXT-ROUND-WORK-2026-05-19.md) | Historical command sheet from 2026-05-19 (superseded by 2026-05-20 roadmap/work-plan docs) |
| [`current-state/archive/ISSUE-SWARM-ROADMAP-2026-05-19.md`](current-state/archive/ISSUE-SWARM-ROADMAP-2026-05-19.md) | Historical: 72-hour swarm roadmap with bounded parallel lanes, wave labels, and stop rules |
| [`current-state/archive/AURORA-ISSUE-SWARM-2026-05-19.md`](current-state/archive/AURORA-ISSUE-SWARM-2026-05-19.md) | Historical: Filed Aurora epics and routed stale design issues into the Track B lane |
| [`current-state/archive/CREDENTIAL-HISTORY-REWRITE-PREFLIGHT-2026-05-19.md`](current-state/archive/CREDENTIAL-HISTORY-REWRITE-PREFLIGHT-2026-05-19.md) | Historical: Redacted history-scan findings and safe rewrite/force-push preflight |
| [`current-state/archive/CREDENTIAL-HISTORY-REWRITE-EXECUTION-2026-05-19.md`](current-state/archive/CREDENTIAL-HISTORY-REWRITE-EXECUTION-2026-05-19.md) | Historical: Execution log of the rewrite, force-updated branches, and post-rewrite recovery steps |
| [`current-state/archive/GITHUB-QUEUE-RECOVERY-2026-05-19.md`](current-state/archive/GITHUB-QUEUE-RECOVERY-2026-05-19.md) | Historical: Queue recovery after rewrite: replacement PRs, CI gate fix, merges, and cleanup |
| [`current-state/archive/AGENT-SWARM-OPERATING-PLAN-2026-05-18.md`](current-state/archive/AGENT-SWARM-OPERATING-PLAN-2026-05-18.md) | Historical agent-swarm lanes and execution order (archived May 2026) |
| [`current-state/archive/SWARM-STATUS-2026-05-18.md`](current-state/archive/SWARM-STATUS-2026-05-18.md) | Historical command-desk status after the first bounded swarm (archived May 2026) |
| [`current-state/archive/DRAFT-PUBLISHING-DISCOVERY-2026-05-18.md`](current-state/archive/DRAFT-PUBLISHING-DISCOVERY-2026-05-18.md) | Historical: Next-batch Notion inventory and local dry-run packs |
| [`current-state/archive/NEXT-PUBLISHING-PLAN-2026-05-18.md`](current-state/archive/NEXT-PUBLISHING-PLAN-2026-05-18.md) | Historical: Security gate, live-post verification, and ranked next publishing plan |
| [`current-state/archive/POST-DRAFT-BACKLOG-AUDIT-2026-05-18.md`](current-state/archive/POST-DRAFT-BACKLOG-AUDIT-2026-05-18.md) | Historical: Read-only audit of public posts, local draft packs, and issue lanes after the overwrite incident |
| [`current-state/archive/TRACK-A-QUICK-FIX-PACK-2026-05-18.md`](current-state/archive/TRACK-A-QUICK-FIX-PACK-2026-05-18.md) | Historical: Production-safe current-site quick-fix pack |
| [`current-state/archive/NAV-IA-DECISION-PACK-2026-05-18.md`](current-state/archive/NAV-IA-DECISION-PACK-2026-05-18.md) | Historical: Navigation and IA decision pack |
| [`current-state/archive/AURORA-VISUAL-REDESIGN-AUDIT-2026-05-18.md`](current-state/archive/AURORA-VISUAL-REDESIGN-AUDIT-2026-05-18.md) | Historical: Aurora visual redesign audit, benchmark frame, and Track B issue rollout map |
| [`current-state/archive/AURORA-STAGING-REPORT-2026-05-18.md`](current-state/archive/AURORA-STAGING-REPORT-2026-05-18.md) | Historical: Local Aurora smoke results and current redesign blocker |
| [`current-state/archive/SITE-AUDIT-2026-05-16.md`](current-state/archive/SITE-AUDIT-2026-05-16.md) | Historical: Reader-facing site audit (Track A punch-list) |
| [`current-state/archive/POST-ENRICHMENT-2026-05-16.md`](current-state/archive/POST-ENRICHMENT-2026-05-16.md) | Historical: Post-enrichment pass + connector rules |
| [`current-state/archive/TRAFFIC-DIAGNOSTIC-2026-05-15.md`](current-state/archive/TRAFFIC-DIAGNOSTIC-2026-05-15.md) | Historical: GSC / traffic dive |
| [`current-state/archive/AURORA-MIGRATION-PLAN.md`](current-state/archive/AURORA-MIGRATION-PLAN.md) | Historical: archived Track B migration plan; its Cloudways and `aurora/v2` steps are retired |
| [`current-state/INCIDENT-2026-05-15-overwritten-post.md`](current-state/INCIDENT-2026-05-15-overwritten-post.md) | Postmortem + safety rules every agent follows |

## 🟢 Current — content & code references

| File | What it covers |
|---|---|
| [`../scripts/notion-to-wp/README.md`](../scripts/notion-to-wp/README.md) | Notion → WP publisher: setup, dry-run, safety guards |
| [`../content/source-packs/content-architecture-2026/README.md`](../content/source-packs/content-architecture-2026/README.md) | Content architecture source pack and body-only WordPress payloads for Trust + Offers and Topic Hubs |
| [`kris-krug-roles-module.md`](kris-krug-roles-module.md) | KK's role-switching framework (voice / tone reference) |
| [`archive-content-mine.md`](archive-content-mine.md) | 20-year blog-archive content mine (2003–2026): bio/credential threads + "from the archives" content backlog, with source links |
| [`../.claude/context/project-context.md`](../.claude/context/project-context.md) | Mission, values, audience, voice |
| [`../.claude/agents-vibe.md`](../.claude/agents-vibe.md) | Agent philosophy & community values |

## 🟢 Current — entry points & contribution

| File | What it covers |
|---|---|
| [`../README.md`](../README.md) | Project overview |
| [`../AGENTS.md`](../AGENTS.md) | Agent orientation — read first if you're an LLM |
| [`../CONTRIBUTING.md`](../CONTRIBUTING.md) | How to contribute (human + agent) |

---

## 🟡 Historical — reference only, may drift

These were written in the era-1 push (Jan–early May 2026) when the plan was "GitHub Actions agent swarm runs against a Cloudways-imported clone of production". That plan was superseded by the two-track model in May 2026. These docs still have architectural and reference value but **do not describe how work happens today**.

| File | What it was for |
|---|---|
| [`archive/architecture.md`](archive/architecture.md) | Architecture of the dormant GitHub Actions agent swarm |
| [`archive/automation-guide.md`](archive/automation-guide.md) | How to operate the dormant swarm |
| [`archive/FIRST-AGENT-SUCCESS.md`](archive/FIRST-AGENT-SUCCESS.md) | Historical record of the first automated agent PR |
| [`archive/testing-results.md`](archive/testing-results.md) | Era-1 test results and now-retired automation follow-ups |
| [`archive/vision.md`](archive/vision.md) | Long-term vision (3–5 years) from era 1 |
| [`archive/roadmap.md`](archive/roadmap.md) | Superseded by [`current-state/archive/ROADMAP.md`](current-state/archive/ROADMAP.md) |
| [`archive/cloudways-setup.md`](archive/cloudways-setup.md) | Historical: retired Cloudways dev-server setup; do not revive (see `AGENTS.md` "Current versus historical") |
| [`archive/local-development-setup.md`](archive/local-development-setup.md) | Local WordPress with Flywheel/Docker. Relevant if/when Track B needs local |
| [`../.claude/context/wordpress-setup.md`](../.claude/context/wordpress-setup.md) | Historical Cloudways note (details redacted); **not** the prod config |
| [`../.claude/naming-conventions.md`](../.claude/naming-conventions.md) | Era-1 code naming guide written for the retired swarm |
| [`../.claude/common-failures.md`](../.claude/common-failures.md) | Era-1 failure patterns, including retired swarm operations |

Every file in this table opens with a `STATUS: Historical` banner pointing at its current replacement, if one exists. The eight era-1 docs moved from `docs/` to [`archive/`](archive/) on 2026-12-06 with `git mv`. The swarm's agent definitions (`.github/agents/`), state records, config and its two disabled workflows were deleted on 2026-11-12 (#1220); git history keeps them.

---

## 📂 Other directories worth knowing

| Path | What's there |
|---|---|
| [`../content/drafts/`](../content/drafts/) | Notion-derived post drafts before publication |
| [`../fixes/`](../fixes/) | Production-ready code snippets + per-issue fix proposals |
| [`../inc/`](../inc/) | Custom WordPress modules (currently: `digital-composting.php`) |
| [`../issues-to-create/`](../issues-to-create/) | Historical issue payloads and a few contingent stubs; new issues are written directly on GitHub |
| [`../backup/`](../backup/) | Backup manifests (archives themselves are gitignored) |
| [`../.github/`](../.github/) | Workflows, issue templates, PR template, Dependabot config |

---

**Front door refreshed:** 2026-11-11. Historical index review: 2026-09-21 (#1070). This index does not exhaustively list every dated file under `docs/current-state/`; use its front-door index and `make status-readonly` for current truth. The September stale-scout inventories are archived under [`archive/audits/`](archive/audits/). Update this index whenever documentation is added, removed, or reclassified. Archived May 2026 rows above are historical evidence, not current lanes.
