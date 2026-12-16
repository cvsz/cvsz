# ZEAZDEV Repository Portfolio

> **Audit date:** 2026-12-16 (Asia/Bangkok)  
> **Scope:** GitHub account `cvsz`; read-only inventory and documentation-led duplication triage.  
> **Inventory source:** GitHub repository search `user:cvsz`, pages 1–2, 100 + 92 results.  
> **Baseline repository:** `cvsz/cvsz` default branch at audited commit `90a37c4b4c067e7651c9ae682745850c12142323`.  
> **Audit branch:** `audit/zeazdev-repository-portfolio-20261216`.

## Executive summary

| Measure | Result |
|---|---:|
| Repositories returned by search | 192 |
| Unique repository names | 192 |
| Public | 146 |
| Private | 46 |
| Archived | 15 |
| Non-archived | 177 |
| README documents inspected in this pass | 40+ (selected high-overlap and representative repositories) |
| Confirmed function-level duplicate pairs | 1 |
| Full-repository hash/AST/dependency graph comparison | Not performed; targeted source-file inspection found one duplicated function-level implementation |

**Important scope distinction:** all 192 repositories were inventoried. This is not yet a full source-code clone/hash/AST audit of every repository. A targeted file-level comparison did identify one near-identical MCP connector implementation duplicated between `zcoder` and the embedded `zaicoder` app in `zworkforce`. The available GitHub read interface supports metadata and file reads, but does not provide a bulk checkout/runtime in this session. Therefore the matrix labels likely overlap separately from confirmed code duplication. No repository is recommended for deletion based on this pass alone.

## Portfolio operating model

Recommended rule: **one canonical owner per capability; multiple products may consume it through versioned contracts.** Do not force unrelated products into a monorepo solely to reduce repository count.

Proposed platform ownership (subject to source-level validation and owner approval):

- `zworkforce`: governed AI workforce / orchestration control plane.
- `zwslcore`: local WSL2/Linux inference and provider runtime.
- `zidp`: identity authority (OIDC/OAuth, account lifecycle and auth policy).
- `zbase`: S3-compatible storage control plane (verify current product boundary; README describes S3Vault over SeaweedFS).
- `zrouter`: model/provider routing only if it is not already a bounded module inside `zworkforce` or `zwslcore`.
- `zeaz-platform`: Cloudflare Zero Trust / shared infrastructure ownership.
- `zeaz-web`: corporate public website and app directory.
- `ztemplate`: project template and governance baseline, not a runtime application.
- Product-specific repositories (ERP, commerce, education, media, trading) remain separate where product/data/security boundaries justify it.

## Highest-priority overlap clusters

### A. AI coding and agent execution — P0

Candidates: `zcoder`, `zai-coder`, `zcoder-claude`, `zcodex`, `aicoder`, `nclaude`, `nclaude-installer`, `zsp-aitool`, `zTransgentic`, `zworkforce`, `zjavis`, `zloop`, `zagents-generator`, `agent-harness-generator`, `openbot`, `zopb`.

Observed README evidence:
- `zcoder` describes an enterprise AI coding platform spanning CLI/TUI/Web/API, autonomous agent runtime, local inference, GitHub orchestration, MCP and enterprise control plane.
- `zai-coder` describes a local-first autonomous agent operations plane with policy-gated actions, offline RAG and marketplace skills.
- `zcoder-claude` describes a Claude-first coding/agent CLI with MCP, skills, plugins, web/TUI and developer automation.
- `zworkforce` describes a governed multi-tenant AI workforce control plane with durable workers, workflows, policy, approvals and MCP.
- `zTransgentic` describes a local-first MCP interoperability runtime with encrypted project memory, handoffs and provider sessions.
- `zsp-aitool` is a Shopee affiliate content SaaS with OCR and video composition, not a general-purpose coding agent.

**Assessment:** strong functional overlap among coding/agent platforms, but several have distinct provider or runtime boundaries. Candidate architecture: one canonical orchestration/control plane (`zworkforce`), one canonical developer coding product (`zcoder` or a deliberate successor), provider adapters as modules/plugins, and a separately versioned portable MCP/memory runtime only if Transgentic's contracts are genuinely reusable. Do not merge before comparing APIs, task state, tool permission model, session/memory stores and worker lifecycle.

### B. Platform foundations and infrastructure — P0

Candidates: `zeazdev`, `zeaz`, `zeaz-platform`, `z-platform`, `ZeaZDev-Omega`, `zeaz-meta`, `zeaz-web`, `zcloud`, `zwslcore`, `zbase`, `zrouter`, `zhelm`, `z-prov`, `zgpu`, `zos`.

Observed README evidence:
- `zeaz-platform` describes a GitOps-ready Cloudflare Zero Trust platform and says standalone product repositories live outside its monorepo.
- `zeaz-web` describes a standalone corporate website and Worker API for `www.zeaz.dev`.
- `z-platform` describes itself as a clean platform foundation extracted incrementally from `zeaz-platform`, with an explicit migration manifest and a policy against bulk-copying legacy apps.
- `zwslcore` describes a WSL2-first local AI runtime with Ollama, LiteLLM, provider gateway and Open WebUI.
- `zbase` describes S3Vault as an identity/policy/signing control plane in front of SeaweedFS; it is not an S3 protocol implementation.
- `zcloud` describes an offline CloudPanel operations cockpit, not an infrastructure executor.
- `zeaz` README currently describes the MooPiew restaurant commerce application and zERP ingress; repository name alone is misleading.

**Assessment:** the clearest documented migration overlap is `zeaz-platform` ↔ `z-platform`. Treat the former as legacy/source of record until its migration manifest proves each component moved and parity/rollback gates pass. Keep `zeaz-web` separate if it owns only corporate website/API. Do not treat `zcloud` as an infrastructure executor; its README explicitly says it does not install CloudPanel, apply infrastructure or execute remote commands.

### C. ERP / commerce / accounting — P0

Candidates: `cme`, `cmeerp`, `zsme`, `zbiz`, `zeaz`, `zttato-platform`, `zbugs`, `zttshop-php`, `zsp-aitool`.

Observed README evidence:
- `cme` is a broad ERP/commerce platform with PIM, inventory, procurement, manufacturing, OMS, CRM, accounting and content workflows.
- `cmeerp` is a monorepo describing restaurant/POS, zERP and zTrader workspaces.
- `zsme` is a Thailand-first SME accounting and business-finance product with double-entry ledger, AR/AP, VAT and withholding-tax workflows.
- `zttato-platform` is a TikTok creator publishing platform and explicitly separates commerce sources, affiliate core, content/media and distribution.
- `zbugs` is currently a discovery/documentation foundation, not an implemented storefront/payment/fulfilment service.
- `zttshop-php` is a PHP TikTok Shop API SDK, not a commerce application.

**Assessment:** potential ERP/accounting domain duplication between `cme`, `cmeerp`, `zsme`, `zbiz`, and the zERP capability mentioned by `zeaz`. Product boundaries must be defined: ERP core vs accounting ledger vs POS vertical vs connector SDK vs creator/affiliate SaaS. Prefer shared accounting contracts and integration APIs over premature repository merging.

### D. Identity, security and operations — P1

Candidates: `zidp`, `zsecure`, `zSafeGuard`, `zeye`, `zdash`, `zacp`, `open-code-review`, `streamdbc`.

Observed README evidence:
- `zidp` explicitly positions itself as central identity/authentication/authorization and federation plane.
- `zsecure` is a FastAPI security-first application starter/reference with its own sessions, authorization and DevSecOps pipeline.
- `zdash` is an AI operations dashboard/agent runtime, so compare its control/observability boundary with `zworkforce`.
- `zeye` is a local Agent DVR/CCTV deployment stack, not a general security control plane.

**Assessment:** `zidp` should be the identity authority if its implementation and security gates validate. `zsecure` may remain a starter/reference application; it should not become a competing identity authority. Compare `zdash` and `zworkforce` for task execution, approval, audit and worker lifecycle overlap.

### E. Learning — P1

Candidates: `zlms`, `zlms-prod`, `zAcademy`, `zeclass`, `zearn`, `zworkshop`, `course-zeaz`, `learnship`.

README evidence confirms `zlms-prod` is a legacy ASP.NET Web Forms LMS for police training and `zAcademy` targets a multi-tenant academy SaaS. These are not automatically duplicates: one is legacy vertical software, the other a new academy platform. Determine canonical LMS core, migration requirements and data-retention constraints before any consolidation.

### F. Messaging, social and commerce automation — P1

Candidates: `zLinebot`, `zLinebot-automos`, `zlttbots`, `zttlbots`, `tiktok-shop-bot`, `tiktok-shop-sdk`, `tiktokshop-php`, `cfc-bot-manager`, `zeto`, `fb_scheduler`.

README evidence:
- `zLinebot` describes an expansive LINE/AI/data/cloud platform.
- `zLinebot-automos` describes a deployable CRM + LINE automation stack (FastAPI, Kafka, React, Postgres, Redis).
- `zeto` describes Facebook Page content generation/scheduling/publishing.
- `tiktokshop-php` describes an SDK; `zttato-platform` describes a creator publishing product; `zsp-aitool` describes affiliate content production.

**Assessment:** separate channel adapters/SDKs from workflow engine and creator/affiliate product. Compare duplicated campaign scheduler, content queue, OAuth/token storage, webhook verification and analytics implementations.

### G. Finance / trading / digital assets — P1

Candidates: `binance-bot`, `zwallet`, `zeapay`, `zmoney`, `zcoin`, `zypto`, `zeazchain`, `zkbtrader`, `class.truewallet.php`, `zasi`, `zspin`, `zluna`. `zpay` and `zpay-android` remain unclassified until their product and source boundaries are verified.

**Assessment:** product domains may be independent, but shared money movement must not be implemented independently without shared ledger/idempotency/reconciliation/risk controls. `binance-bot` is a trading execution application; it is not the payment/wallet authority. Require explicit boundary between simulated credits (`zluna`), real-money payments, custody/wallet, and exchange trading.

### H. Media, gaming and creative — P2

Candidates: `zmovie`, `zneondrive`, `zplay`, `zluna`, `zspin`, `zsticker`, `zGaming`, `sadwave-studio`, `amuse`, `ComfyUI`.

**Assessment:** do not merge independent media/game products. Identify reusable media rendering, asset storage, job queue and AI inference components. `ComfyUI` should be treated as upstream/third-party until repository ownership/fork status is verified.

## Repository inventory (192)

The following is the complete result set returned by the two GitHub search pages at audit time. `Size` is GitHub's repository size field (KB), not a source-code similarity score.

| Repository | Triage domain | Visibility | GitHub state | Default branch | Size KB |
|---|---|---|---|---|---:|
| [`.github-private`](https://github.com/cvsz/.github-private) | Other / unclassified | private | ACTIVE (GitHub metadata) | `main` | 48 |
| [`ABTPi18n`](https://github.com/cvsz/ABTPi18n) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 1073 |
| [`adk-python`](https://github.com/cvsz/adk-python) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 34199 |
| [`adminer`](https://github.com/cvsz/adminer) | Other / unclassified | public | ACTIVE (GitHub metadata) | `master` | 8407 |
| [`agent-harness-generator`](https://github.com/cvsz/agent-harness-generator) | AI / Agent / Developer tooling | public | ACTIVE (GitHub metadata) | `main` | 12150 |
| [`ai-unified-export`](https://github.com/cvsz/ai-unified-export) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 145 |
| [`aicoder`](https://github.com/cvsz/aicoder) | AI / Agent / Developer tooling | public | ACTIVE (GitHub metadata) | `main` | 16923 |
| [`aioci-content-summary`](https://github.com/cvsz/aioci-content-summary) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 1342 |
| [`amuse`](https://github.com/cvsz/amuse) | Media / Creative / Gaming | public | ACTIVE (GitHub metadata) | `main` | 8610 |
| [`autoc`](https://github.com/cvsz/autoc) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 20555 |
| [`autodj`](https://github.com/cvsz/autodj) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 34760 |
| [`awesome-copilot`](https://github.com/cvsz/awesome-copilot) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 1864 |
| [`binance-bot`](https://github.com/cvsz/binance-bot) | Finance / Trading / Crypto | public | ACTIVE (GitHub metadata) | `main` | 534 |
| [`build-hours`](https://github.com/cvsz/build-hours) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 114626 |
| [`bully-android`](https://github.com/cvsz/bully-android) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 48 |
| [`cars-for-sale-php-website`](https://github.com/cvsz/cars-for-sale-php-website) | Other / unclassified | public | ACTIVE (GitHub metadata) | `master` | 1360 |
| [`cfc-bot-manager`](https://github.com/cvsz/cfc-bot-manager) | Messaging / Social / Automation | public | ACTIVE (GitHub metadata) | `main` | 8039 |
| [`chatrdc`](https://github.com/cvsz/chatrdc) | Messaging / Social / Automation | public | ACTIVE (GitHub metadata) | `main` | 265 |
| [`class.truewallet.php`](https://github.com/cvsz/class.truewallet.php) | Finance / Trading / Crypto | private | ACTIVE (GitHub metadata) | `master` | 8 |
| [`Claude-OSINT`](https://github.com/cvsz/Claude-OSINT) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 1385 |
| [`clipbucket`](https://github.com/cvsz/clipbucket) | Other / unclassified | public | ARCHIVED | `master` | 47621 |
| [`clipbucketv3`](https://github.com/cvsz/clipbucketv3) | Other / unclassified | public | ARCHIVED | `master` | 11594 |
| [`cloud-code-custom-samples-example`](https://github.com/cvsz/cloud-code-custom-samples-example) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 3666 |
| [`cme`](https://github.com/cvsz/cme) | ERP / Commerce / Business | public | ACTIVE (GitHub metadata) | `main` | 368 |
| [`cmeerp`](https://github.com/cvsz/cmeerp) | ERP / Commerce / Business | private | ACTIVE (GitHub metadata) | `main` | 5807 |
| [`codex-universal`](https://github.com/cvsz/codex-universal) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 55 |
| [`ComfyUI`](https://github.com/cvsz/ComfyUI) | Media / Creative / Gaming | public | ACTIVE (GitHub metadata) | `master` | 93161 |
| [`CORA`](https://github.com/cvsz/CORA) | Other / unclassified | public | ARCHIVED | `master` | 31527 |
| [`course-zeaz`](https://github.com/cvsz/course-zeaz) | Education / Learning | public | ACTIVE (GitHub metadata) | `main` | 9 |
| [`cvsz`](https://github.com/cvsz/cvsz) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 90 |
| [`desktop-tutorial`](https://github.com/cvsz/desktop-tutorial) | Other / unclassified | private | ACTIVE (GitHub metadata) | `main` | 0 |
| [`everything-claude-code`](https://github.com/cvsz/everything-claude-code) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 49970 |
| [`everything-gemini-code`](https://github.com/cvsz/everything-gemini-code) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 2363 |
| [`fb_scheduler`](https://github.com/cvsz/fb_scheduler) | Messaging / Social / Automation | private | ACTIVE (GitHub metadata) | `main` | 16 |
| [`FluxCP`](https://github.com/cvsz/FluxCP) | Other / unclassified | public | ARCHIVED | `master` | 2512 |
| [`free-claude-code`](https://github.com/cvsz/free-claude-code) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 5924 |
| [`gemini-cli`](https://github.com/cvsz/gemini-cli) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 105149 |
| [`git-env-manager`](https://github.com/cvsz/git-env-manager) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 185 |
| [`golang-samples`](https://github.com/cvsz/golang-samples) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 63390 |
| [`GPTxCODEX-CONFIG`](https://github.com/cvsz/GPTxCODEX-CONFIG) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 139 |
| [`learnship`](https://github.com/cvsz/learnship) | Education / Learning | private | ACTIVE (GitHub metadata) | `main` | 59212 |
| [`livescan`](https://github.com/cvsz/livescan) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 111 |
| [`mssql-jdbc`](https://github.com/cvsz/mssql-jdbc) | Other / unclassified | public | ACTIVE (GitHub metadata) | `master` | 568 |
| [`my-virtual-office`](https://github.com/cvsz/my-virtual-office) | Other / unclassified | private | ACTIVE (GitHub metadata) | `main` | 4599 |
| [`nclaude`](https://github.com/cvsz/nclaude) | AI / Agent / Developer tooling | public | ACTIVE (GitHub metadata) | `main` | 18584 |
| [`nclaude-installer`](https://github.com/cvsz/nclaude-installer) | AI / Agent / Developer tooling | private | ACTIVE (GitHub metadata) | `fix/nclaude-installer-rollback-latency-sorting` | 29 |
| [`NEMO`](https://github.com/cvsz/NEMO) | Other / unclassified | public | ARCHIVED | `pre_3p0` | 9545 |
| [`nodejs-docs-samples`](https://github.com/cvsz/nodejs-docs-samples) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 109166 |
| [`OmegaQuant`](https://github.com/cvsz/OmegaQuant) | Other / unclassified | private | ACTIVE (GitHub metadata) | `main` | 8 |
| [`one-api`](https://github.com/cvsz/one-api) | Other / unclassified | public | ACTIVE (GitHub metadata) | `master` | 1346 |
| [`opcode`](https://github.com/cvsz/opcode) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 501 |
| [`open-code-review`](https://github.com/cvsz/open-code-review) | Identity / Security / Operations | public | ACTIVE (GitHub metadata) | `main` | 58956 |
| [`open-webui`](https://github.com/cvsz/open-webui) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 364120 |
| [`openapi-builder`](https://github.com/cvsz/openapi-builder) | Other / unclassified | public | ACTIVE (GitHub metadata) | `master` | 531 |
| [`openbot`](https://github.com/cvsz/openbot) | AI / Agent / Developer tooling | public | ACTIVE (GitHub metadata) | `main` | 653492 |
| [`opencode`](https://github.com/cvsz/opencode) | Other / unclassified | public | ACTIVE (GitHub metadata) | `dev` | 329862 |
| [`openkore`](https://github.com/cvsz/openkore) | Other / unclassified | public | ARCHIVED | `master` | 179221 |
| [`OpenROBots`](https://github.com/cvsz/OpenROBots) | Other / unclassified | public | ACTIVE (GitHub metadata) | `master` | 250047 |
| [`openssh-windows`](https://github.com/cvsz/openssh-windows) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 85 |
| [`passport-reader`](https://github.com/cvsz/passport-reader) | Other / unclassified | private | ACTIVE (GitHub metadata) | `master` | 173 |
| [`phonegap-plugins`](https://github.com/cvsz/phonegap-plugins) | Other / unclassified | public | ACTIVE (GitHub metadata) | `master` | 57689 |
| [`polaidbc`](https://github.com/cvsz/polaidbc) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 2252 |
| [`python-docs-samples`](https://github.com/cvsz/python-docs-samples) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 304147 |
| [`qwen-gen`](https://github.com/cvsz/qwen-gen) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 887 |
| [`rathena`](https://github.com/cvsz/rathena) | Other / unclassified | public | ARCHIVED | `master` | 182814 |
| [`rea`](https://github.com/cvsz/rea) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 74486 |
| [`realtime-collaborative-editor`](https://github.com/cvsz/realtime-collaborative-editor) | Other / unclassified | private | ACTIVE (GitHub metadata) | `master` | 144 |
| [`rs-csv-importer`](https://github.com/cvsz/rs-csv-importer) | Other / unclassified | public | ACTIVE (GitHub metadata) | `master` | 222 |
| [`sadwave-studio`](https://github.com/cvsz/sadwave-studio) | Media / Creative / Gaming | public | ACTIVE (GitHub metadata) | `main` | 274 |
| [`SECGenerator`](https://github.com/cvsz/SECGenerator) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 19 |
| [`sto`](https://github.com/cvsz/sto) | Other / unclassified | private | ACTIVE (GitHub metadata) | `main` | 1871 |
| [`streamdbc`](https://github.com/cvsz/streamdbc) | Identity / Security / Operations | public | ACTIVE (GitHub metadata) | `main` | 12757 |
| [`tiktok-shop-bot`](https://github.com/cvsz/tiktok-shop-bot) | Messaging / Social / Automation | private | ACTIVE (GitHub metadata) | `main` | 14 |
| [`tiktok-shop-sdk`](https://github.com/cvsz/tiktok-shop-sdk) | Messaging / Social / Automation | public | ACTIVE (GitHub metadata) | `main` | 2573 |
| [`tiktokshop-php`](https://github.com/cvsz/tiktokshop-php) | Messaging / Social / Automation | public | ACTIVE (GitHub metadata) | `master` | 130 |
| [`traccar`](https://github.com/cvsz/traccar) | Other / unclassified | public | ARCHIVED | `master` | 8206 |
| [`traccar-client-android`](https://github.com/cvsz/traccar-client-android) | Other / unclassified | public | ARCHIVED | `master` | 761 |
| [`traccar-client-ios`](https://github.com/cvsz/traccar-client-ios) | Other / unclassified | public | ARCHIVED | `master` | 398 |
| [`traccar-manager-android`](https://github.com/cvsz/traccar-manager-android) | Other / unclassified | public | ARCHIVED | `master` | 357 |
| [`traccar-manager-ios`](https://github.com/cvsz/traccar-manager-ios) | Other / unclassified | public | ARCHIVED | `master` | 290 |
| [`traccar-web`](https://github.com/cvsz/traccar-web) | Other / unclassified | public | ARCHIVED | `master` | 428 |
| [`traccar-web-1`](https://github.com/cvsz/traccar-web-1) | Other / unclassified | public | ARCHIVED | `dev` | 33138 |
| [`TraccarInstaller`](https://github.com/cvsz/TraccarInstaller) | Other / unclassified | public | ARCHIVED | `master` | 82 |
| [`UnrealEngine`](https://github.com/cvsz/UnrealEngine) | Other / unclassified | private | ACTIVE (GitHub metadata) | `release` | 18196884 |
| [`uperfect`](https://github.com/cvsz/uperfect) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 2674 |
| [`vesta`](https://github.com/cvsz/vesta) | Other / unclassified | public | ACTIVE (GitHub metadata) | `master` | 16233 |
| [`vscode`](https://github.com/cvsz/vscode) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 1195399 |
| [`wowza-server`](https://github.com/cvsz/wowza-server) | Other / unclassified | private | ACTIVE (GitHub metadata) | `main` | 6037 |
| [`z-platform`](https://github.com/cvsz/z-platform) | Platform / Cloud / Infrastructure | public | ACTIVE (GitHub metadata) | `main` | 15239 |
| [`z-prov`](https://github.com/cvsz/z-prov) | Platform / Cloud / Infrastructure | public | ACTIVE (GitHub metadata) | `main` | 504 |
| [`z-spark`](https://github.com/cvsz/z-spark) | Other / unclassified | private | ACTIVE (GitHub metadata) | `main` | 989 |
| [`z-world`](https://github.com/cvsz/z-world) | Platform / Cloud / Infrastructure | private | ACTIVE (GitHub metadata) | `main` | 126 |
| [`zAcademy`](https://github.com/cvsz/zAcademy) | Education / Learning | private | ACTIVE (GitHub metadata) | `main` | 245 |
| [`zacp`](https://github.com/cvsz/zacp) | Identity / Security / Operations | public | ACTIVE (GitHub metadata) | `main` | 337 |
| [`zadsystem`](https://github.com/cvsz/zadsystem) | ERP / Commerce / Business | public | ACTIVE (GitHub metadata) | `main` | 235 |
| [`zaff`](https://github.com/cvsz/zaff) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 301 |
| [`zaffhub`](https://github.com/cvsz/zaffhub) | Other / unclassified | private | ACTIVE (GitHub metadata) | `main` | 62 |
| [`zaffiliate`](https://github.com/cvsz/zaffiliate) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 1629 |
| [`zagents-generator`](https://github.com/cvsz/zagents-generator) | AI / Agent / Developer tooling | public | ACTIVE (GitHub metadata) | `master` | 6424 |
| [`zai`](https://github.com/cvsz/zai) | AI / Agent / Developer tooling | private | ACTIVE (GitHub metadata) | `master` | 578 |
| [`zai-coder`](https://github.com/cvsz/zai-coder) | AI / Agent / Developer tooling | public | ACTIVE (GitHub metadata) | `main` | 50830 |
| [`zaiman`](https://github.com/cvsz/zaiman) | Other / unclassified | private | ACTIVE (GitHub metadata) | `main` | 3691 |
| [`zalive`](https://github.com/cvsz/zalive) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 1743 |
| [`zanything`](https://github.com/cvsz/zanything) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 265 |
| [`zasi`](https://github.com/cvsz/zasi) | Finance / Trading / Crypto | public | ACTIVE (GitHub metadata) | `main` | 33358 |
| [`Zasino`](https://github.com/cvsz/Zasino) | Other / unclassified | private | ACTIVE (GitHub metadata) | `main` | 38821 |
| [`zausi`](https://github.com/cvsz/zausi) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 171 |
| [`zbase`](https://github.com/cvsz/zbase) | Platform / Cloud / Infrastructure | public | ACTIVE (GitHub metadata) | `main` | 389 |
| [`zbiz`](https://github.com/cvsz/zbiz) | ERP / Commerce / Business | public | ACTIVE (GitHub metadata) | `main` | 37 |
| [`zbugs`](https://github.com/cvsz/zbugs) | ERP / Commerce / Business | public | ACTIVE (GitHub metadata) | `main` | 362 |
| [`zc`](https://github.com/cvsz/zc) | Platform / Cloud / Infrastructure | public | ACTIVE (GitHub metadata) | `main` | 60281 |
| [`zcamfrog`](https://github.com/cvsz/zcamfrog) | Messaging / Social / Automation | public | ACTIVE (GitHub metadata) | `main` | 490 |
| [`zchat`](https://github.com/cvsz/zchat) | Messaging / Social / Automation | public | ACTIVE (GitHub metadata) | `main` | 33565 |
| [`zcino`](https://github.com/cvsz/zcino) | Other / unclassified | private | ACTIVE (GitHub metadata) | `main` | 484 |
| [`zcloud`](https://github.com/cvsz/zcloud) | Platform / Cloud / Infrastructure | private | ACTIVE (GitHub metadata) | `main` | 581 |
| [`zcoder`](https://github.com/cvsz/zcoder) | AI / Agent / Developer tooling | public | ACTIVE (GitHub metadata) | `main` | 7379 |
| [`zcoder-claude`](https://github.com/cvsz/zcoder-claude) | AI / Agent / Developer tooling | public | ACTIVE (GitHub metadata) | `main` | 1892 |
| [`zcodex`](https://github.com/cvsz/zcodex) | AI / Agent / Developer tooling | public | ACTIVE (GitHub metadata) | `main` | 690 |
| [`zcoin`](https://github.com/cvsz/zcoin) | Finance / Trading / Crypto | public | ACTIVE (GitHub metadata) | `main` | 1853 |
| [`zcsc`](https://github.com/cvsz/zcsc) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 22116 |
| [`zdash`](https://github.com/cvsz/zdash) | Identity / Security / Operations | public | ACTIVE (GitHub metadata) | `main` | 24683 |
| [`zdev`](https://github.com/cvsz/zdev) | Platform / Cloud / Infrastructure | private | ACTIVE (GitHub metadata) | `main` | 10 |
| [`zeapay`](https://github.com/cvsz/zeapay) | Finance / Trading / Crypto | private | ACTIVE (GitHub metadata) | `main` | 96 |
| [`zearn`](https://github.com/cvsz/zearn) | Education / Learning | public | ACTIVE (GitHub metadata) | `main` | 114 |
| [`zeaz`](https://github.com/cvsz/zeaz) | ERP / Commerce / Business | public | ACTIVE (GitHub metadata) | `main` | 9313 |
| [`zeaz-ai-command-center`](https://github.com/cvsz/zeaz-ai-command-center) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 588 |
| [`zeaz-meta`](https://github.com/cvsz/zeaz-meta) | Platform / Cloud / Infrastructure | public | ACTIVE (GitHub metadata) | `main` | 307 |
| [`zeaz-platform`](https://github.com/cvsz/zeaz-platform) | Platform / Cloud / Infrastructure | private | ACTIVE (GitHub metadata) | `main` | 638590 |
| [`zeaz-web`](https://github.com/cvsz/zeaz-web) | Platform / Cloud / Infrastructure | public | ACTIVE (GitHub metadata) | `main` | 173 |
| [`zeazchain`](https://github.com/cvsz/zeazchain) | Finance / Trading / Crypto | public | ACTIVE (GitHub metadata) | `main` | 224 |
| [`zeazdev`](https://github.com/cvsz/zeazdev) | Platform / Cloud / Infrastructure | public | ACTIVE (GitHub metadata) | `branch` | 910 |
| [`ZeaZDev-Omega`](https://github.com/cvsz/ZeaZDev-Omega) | Platform / Cloud / Infrastructure | private | ACTIVE (GitHub metadata) | `main` | 71 |
| [`zeclass`](https://github.com/cvsz/zeclass) | Education / Learning | public | ACTIVE (GitHub metadata) | `main` | 915 |
| [`zedge`](https://github.com/cvsz/zedge) | Platform / Cloud / Infrastructure | public | ACTIVE (GitHub metadata) | `main` | 13088 |
| [`zeto`](https://github.com/cvsz/zeto) | ERP / Commerce / Business | public | ACTIVE (GitHub metadata) | `main` | 533 |
| [`zeye`](https://github.com/cvsz/zeye) | Identity / Security / Operations | private | ACTIVE (GitHub metadata) | `main` | 89 |
| [`zGaming`](https://github.com/cvsz/zGaming) | Media / Creative / Gaming | private | ACTIVE (GitHub metadata) | `main` | 1362 |
| [`zgitcp`](https://github.com/cvsz/zgitcp) | Platform / Cloud / Infrastructure | public | ACTIVE (GitHub metadata) | `main` | 87 |
| [`zgpu`](https://github.com/cvsz/zgpu) | Platform / Cloud / Infrastructure | public | ACTIVE (GitHub metadata) | `main` | 466 |
| [`zhelm`](https://github.com/cvsz/zhelm) | Platform / Cloud / Infrastructure | public | ACTIVE (GitHub metadata) | `main` | 267 |
| [`zidp`](https://github.com/cvsz/zidp) | Identity / Security / Operations | public | ACTIVE (GitHub metadata) | `main` | 167 |
| [`zjavis`](https://github.com/cvsz/zjavis) | AI / Agent / Developer tooling | public | ACTIVE (GitHub metadata) | `main` | 3571 |
| [`zkbtrader`](https://github.com/cvsz/zkbtrader) | Finance / Trading / Crypto | private | ACTIVE (GitHub metadata) | `main` | 167 |
| [`zkids`](https://github.com/cvsz/zkids) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 793 |
| [`zknowbase`](https://github.com/cvsz/zknowbase) | AI / Agent / Developer tooling | public | ACTIVE (GitHub metadata) | `main` | 554 |
| [`zksato`](https://github.com/cvsz/zksato) | Identity / Security / Operations | public | ACTIVE (GitHub metadata) | `main` | 2815 |
| [`zLinebot`](https://github.com/cvsz/zLinebot) | Messaging / Social / Automation | private | ACTIVE (GitHub metadata) | `main` | 1001 |
| [`zLinebot-automos`](https://github.com/cvsz/zLinebot-automos) | Messaging / Social / Automation | private | ACTIVE (GitHub metadata) | `main` | 1403 |
| [`zlms`](https://github.com/cvsz/zlms) | Education / Learning | private | ACTIVE (GitHub metadata) | `main` | 409616 |
| [`zlms-prod`](https://github.com/cvsz/zlms-prod) | Education / Learning | private | ACTIVE (GitHub metadata) | `main` | 426691 |
| [`zloop`](https://github.com/cvsz/zloop) | AI / Agent / Developer tooling | public | ACTIVE (GitHub metadata) | `main` | 158 |
| [`zlttbots`](https://github.com/cvsz/zlttbots) | Messaging / Social / Automation | private | ACTIVE (GitHub metadata) | `main` | 1802 |
| [`zluna`](https://github.com/cvsz/zluna) | Media / Creative / Gaming | public | ACTIVE (GitHub metadata) | `main` | 1504 |
| [`zmoney`](https://github.com/cvsz/zmoney) | Finance / Trading / Crypto | public | ACTIVE (GitHub metadata) | `main` | 602 |
| [`zmovie`](https://github.com/cvsz/zmovie) | Media / Creative / Gaming | public | ACTIVE (GitHub metadata) | `main` | 1593 |
| [`zmusic`](https://github.com/cvsz/zmusic) | Other / unclassified | public | ACTIVE (GitHub metadata) | `feat/enterprise-implementation` | 283 |
| [`zneondrive`](https://github.com/cvsz/zneondrive) | Media / Creative / Gaming | public | ACTIVE (GitHub metadata) | `main` | 10049 |
| [`zoffice`](https://github.com/cvsz/zoffice) | Platform / Cloud / Infrastructure | private | ACTIVE (GitHub metadata) | `main` | 4295 |
| [`zok`](https://github.com/cvsz/zok) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 1211 |
| [`zomega`](https://github.com/cvsz/zomega) | Platform / Cloud / Infrastructure | public | ACTIVE (GitHub metadata) | `main` | 478 |
| [`zopb`](https://github.com/cvsz/zopb) | AI / Agent / Developer tooling | public | ACTIVE (GitHub metadata) | `main` | 157044 |
| [`zos`](https://github.com/cvsz/zos) | Platform / Cloud / Infrastructure | public | ACTIVE (GitHub metadata) | `main` | 1433 |
| [`zpay`](https://github.com/cvsz/zpay) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 1161 |
| [`zpay-android`](https://github.com/cvsz/zpay-android) | Other / unclassified | private | ACTIVE (GitHub metadata) | `main` | 942 |
| [`zpilot`](https://github.com/cvsz/zpilot) | AI / Agent / Developer tooling | public | ACTIVE (GitHub metadata) | `main` | 224 |
| [`zplay`](https://github.com/cvsz/zplay) | Media / Creative / Gaming | public | ACTIVE (GitHub metadata) | `main` | 178 |
| [`zpwsh`](https://github.com/cvsz/zpwsh) | Platform / Cloud / Infrastructure | public | ACTIVE (GitHub metadata) | `main` | 33 |
| [`zremote`](https://github.com/cvsz/zremote) | AI / Agent / Developer tooling | private | ACTIVE (GitHub metadata) | `main` | 48 |
| [`zrepro`](https://github.com/cvsz/zrepro) | Platform / Cloud / Infrastructure | public | ACTIVE (GitHub metadata) | `main` | 638 |
| [`zrouter`](https://github.com/cvsz/zrouter) | AI / Agent / Developer tooling | public | ACTIVE (GitHub metadata) | `feature/complete-router-v1.0.0` | 28353 |
| [`zSafeGuard`](https://github.com/cvsz/zSafeGuard) | Identity / Security / Operations | public | ACTIVE (GitHub metadata) | `main` | 97 |
| [`zsecure`](https://github.com/cvsz/zsecure) | Identity / Security / Operations | public | ACTIVE (GitHub metadata) | `main` | 120 |
| [`zsme`](https://github.com/cvsz/zsme) | ERP / Commerce / Business | public | ACTIVE (GitHub metadata) | `main` | 653 |
| [`zsp-aitool`](https://github.com/cvsz/zsp-aitool) | ERP / Commerce / Business | public | ACTIVE (GitHub metadata) | `main` | 2846 |
| [`zspin`](https://github.com/cvsz/zspin) | Media / Creative / Gaming | public | ACTIVE (GitHub metadata) | `main` | 210 |
| [`zsticker`](https://github.com/cvsz/zsticker) | Media / Creative / Gaming | private | ACTIVE (GitHub metadata) | `main` | 218 |
| [`ztemplate`](https://github.com/cvsz/ztemplate) | Platform / Cloud / Infrastructure | public | ACTIVE (GitHub metadata) | `main` | 283 |
| [`zTransgentic`](https://github.com/cvsz/zTransgentic) | AI / Agent / Developer tooling | private | ACTIVE (GitHub metadata) | `main` | 112 |
| [`ztsaff`](https://github.com/cvsz/ztsaff) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 356 |
| [`zttato-platform`](https://github.com/cvsz/zttato-platform) | ERP / Commerce / Business | public | ACTIVE (GitHub metadata) | `main` | 8534 |
| [`zttlbots`](https://github.com/cvsz/zttlbots) | Messaging / Social / Automation | private | ACTIVE (GitHub metadata) | `main` | 48 |
| [`zttshop-php`](https://github.com/cvsz/zttshop-php) | Messaging / Social / Automation | public | ACTIVE (GitHub metadata) | `main` | 95 |
| [`zusagi-s26ultra`](https://github.com/cvsz/zusagi-s26ultra) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 238 |
| [`zvath`](https://github.com/cvsz/zvath) | Platform / Cloud / Infrastructure | private | ACTIVE (GitHub metadata) | `main` | 223 |
| [`zveo`](https://github.com/cvsz/zveo) | Other / unclassified | private | ACTIVE (GitHub metadata) | `main` | 509 |
| [`zwallet`](https://github.com/cvsz/zwallet) | Finance / Trading / Crypto | public | ACTIVE (GitHub metadata) | `main` | 1816 |
| [`zwf`](https://github.com/cvsz/zwf) | Other / unclassified | private | ACTIVE (GitHub metadata) | `main` | 1 |
| [`zworkforce`](https://github.com/cvsz/zworkforce) | AI / Agent / Developer tooling | public | ACTIVE (GitHub metadata) | `main` | 34397 |
| [`zworkshop`](https://github.com/cvsz/zworkshop) | Education / Learning | public | ACTIVE (GitHub metadata) | `main` | 170 |
| [`zwslcore`](https://github.com/cvsz/zwslcore) | Platform / Cloud / Infrastructure | public | ACTIVE (GitHub metadata) | `main` | 2205 |
| [`zypto`](https://github.com/cvsz/zypto) | Finance / Trading / Crypto | private | ACTIVE (GitHub metadata) | `main` | 981 |
| [`zytgen`](https://github.com/cvsz/zytgen) | Other / unclassified | public | ACTIVE (GitHub metadata) | `main` | 210 |

## Read-only constraints and evidence limitations

- Repository metadata and README documents were read; no source files were modified in any source repository.
- This audit does not claim full checkout, AST similarity, content hashing, dependency-lockfile comparison, API-schema comparison, schema/migration comparison, or runtime test execution across all repositories.
- GitHub search output did not provide reliable fork-parent metadata in this response. Fork lineage remains unknown until repository metadata is fetched directly.
- Branch protection/rulesets, secrets, production deployments, customer usage and repository ownership outside visible GitHub metadata were not audited.
- Some README statements are project-authored claims, not independent verification of implementation or production readiness.
- Archived repositories are retained in the inventory and are not deletion candidates by default.

## Recommended next steps

1. Freeze this inventory as a dated baseline; refresh metadata before making decisions.
2. For every P0 cluster, inspect `AGENTS.md`, architecture docs, package manifests/lockfiles, API specs, database schemas/migrations, Docker/Helm and CI workflows.
3. Clone or otherwise obtain read-only Git object access for candidate pairs; compare Git ancestry, tracked-file hashes excluding generated/vendor/assets, normalized AST/token similarity, dependency graphs and public contracts.
4. Produce per-pair evidence: files matched, similarity method, excluded paths, commit SHAs, API/schema deltas and test parity.
5. Draft ADRs and migration PRs only after product owners approve canonical boundaries; preserve compatibility and rollback.
6. Archive only after traffic/data ownership, consumers, secrets, scheduled jobs, package publishing, domain routes and rollback are verified.

## Status

- **Completed:** 192-repository inventory, visibility/archive/default-branch/size capture, selected README review, preliminary overlap matrix.
- **Partial:** semantic duplication triage across the highest-risk product clusters.
- **Blocked:** full source-code similarity and dependency/API/database comparisons for all 192 repositories without bulk read-only Git checkout or equivalent source-index access.
- **No destructive action:** no source repository was edited, renamed, archived or deleted.


## Targeted source-level evidence (2026-12-16)

### Confirmed function-level duplicate: remote MCP connector

| Repository | File | Blob SHA |
|---|---|---|
| [`cvsz/zcoder`](https://github.com/cvsz/zcoder) | `src/zcoder/agent/tools/mcp.py` | `a7805bc05afbc277383a04f1b0fae0f8170d15ce` |
| [`cvsz/zworkforce`](https://github.com/cvsz/zworkforce) | `apps/zaicoder/backend/src/zaicoder/mcp_connector.py` | `647dea03ce9fb08bb664052c19c15a7d48397f8f` |

Both implement `MCP_CONNECTOR_BETA = "mcp-client-2025-11-20"`, `MCPConfigurationError`, and `build_remote_mcp()`. Both validate HTTPS/non-loopback URLs, validate the server name, require an explicit non-empty tool allowlist, resolve optional authorization tokens from an environment variable, disable unlisted tools by default, defer tool loading, and return the same MCP payload structure. The implementation is near-identical but not byte-identical (formatting/docstrings/type annotations differ).

**Verdict:** `CONFIRMED_DUPLICATE` at function/implementation level. This does not prove repository fork ancestry or justify removing either file. Proposed next action: designate one canonical MCP connector package or maintain a single tested contract with a versioned shared library; preserve each app's public import surface through a compatibility adapter.

### Similar names, distinct policy contracts

- `zworkforce/zworkforce/policy.py`: policy documents with action glob matching, tenant context, deny precedence and grant-aware workspace/process tools.
- `zjavis/src/jarvis/core/policy.py`: capability-permission evaluator returning structured decisions including approval and reauthentication requirements.
- `zcoder/src/zcoder/enterprise/policy.py`: in-memory enterprise rules scoped by global/organization/workspace/user, with separate action/result types.

**Verdict:** `LIKELY_OVERLAP` at product capability level; **not a confirmed code duplicate**. Do not consolidate these engines until their policy semantics, enforcement call sites, tenant model, audit contract and approval lifecycle are compared.

### Product boundary corrections

- `zpay` README identifies an Android Studio / Gemini API app. It is not established as a payment backend and must be removed from payment-platform overlap counts until its actual code boundary is inspected.
- `zeapay` README describes digital-asset infrastructure including ledger/token/compliance/treasury claims.
- `zwallet` README describes a multi-chain wallet/swap/payment application.
- `cme` and `cmeerp` both claim ERP/commerce capabilities but have different described stacks and product compositions; this is domain overlap, not proof of duplicated implementation.
- `zsme` is a separate Thai SME accounting product with double-entry and tax workflows; compare ledger/accounting contracts before sharing or migrating code.

### Targeted source files inspected

- `zcoder/pyproject.toml` (blob `f00e8e54e3f5b16a48e7d42f79612876f570fbdb`): Python package `zcoder`, Python >=3.12, dependencies include httpx/Textual and optional FastAPI/Anthropic/PostgreSQL extras.
- `zai-coder/pyproject.toml` (blob `f6bc3177fb2f7ad953ef8bb9de88acd04509d4b3`): standalone package `zai-coder-standalone`, Python >=3.10, no mandatory dependencies; distinct package layout/declared dependency model.
- `zworkforce/ARCHITECTURE.md` (blob `431c25523b6beb909b0447c8b3da839d85176656`): durable multi-tenant task control plane with PostgreSQL/SQLite worker leasing, scheduler, policy engine and provider routing.
- `zjavis/src/jarvis/core/policy.py` (blob `f0a7ae514c12ba57e46cb8bde239d988123e58a3`): distinct permission-based decision model.
- `zcoder/src/zcoder/enterprise/policy.py` (blob `1805e8ca6c317e3210c49d83ab27c02a0c78e154`): distinct enterprise rule/result model.
- `z-platform/README.md` (blob `9c33c147229df1b7c1fa2cc1fa82d6fdd9f29fdd`) explicitly identifies itself as an incremental extraction from `zeaz-platform` and says legacy remains migration source of record.
- `cme/README.md` (blob `afa142222c77a542082e436198f23bb8d924539f`), `cmeerp/README.md` (blob `77d7e625c2f2524232fc575552d5b3d717ce3ee6`), `zsme/README.md` (blob `986acc9e461f575273445199053f1aee154b9d29`) establish overlapping accounting/ERP product scope with distinct declared architectures.
- `zLinebot/README.md` (blob `9d0236b251028d281498c537d2d3493ac2ad6aff`) and `zLinebot-automos/README.md` (blob `cafcb0032d3faa309d11f14d33c7054c136a3105`) establish different scope breadth and deployment composition; source-level duplication remains unproven.
- `zpay/README.md` (blob `a3cce50c20ad97d9fc7715a2d6c0969d86febd99`), `zeapay/README.md` (blob `00a065a9aab250c2d586c1da51e3a6e71e9f4646`) and `zwallet/README.md` (blob `386414e22c909eab0082cf4865104fe0e2c2417a`) clarify that these are not interchangeable repository roles.

**Limitations:** file-level evidence was obtained from GitHub default-branch content/search. No complete Git clone, normalized file hash inventory, AST corpus, lockfile comparison, API schema diff or database migration diff has been run across the full 192-repository set.
