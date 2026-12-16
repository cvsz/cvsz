# ZEAZDEV Duplication Matrix

> **Audit date:** 2026-12-16  
> **Method:** repository metadata + selected README/architecture claims. This matrix is a triage register, not a source-code plagiarism or AST-similarity report.  
> **Rule:** `LIKELY_OVERLAP` is not equivalent to `CONFIRMED_DUPLICATE`.

## Verdict definitions

| Verdict | Meaning | Allowed action |
|---|---|---|
| `CONFIRMED_DUPLICATE` | Same capability and substantially same implementation proven by source-level evidence | Propose consolidation; preserve provenance |
| `LIKELY_OVERLAP` | README/product scope materially overlaps | Inspect code/contracts before deciding |
| `SHARED_COMPONENT_CANDIDATE` | Distinct products likely repeat a reusable technical capability | Extract only after contract and ownership review |
| `COMPLEMENTARY` | Components are intended to compose | Keep separate; define integration contract |
| `INDEPENDENT_PRODUCT` | Different business/user/security boundary | Keep separate |
| `LEGACY_MIGRATION_SOURCE` | Older implementation or migration source | Freeze; migrate by evidence and rollback |
| `UPSTREAM_OR_VENDOR` | Likely third-party source or vendor | Verify fork/license; do not treat as ZEAZ product |
| `UNKNOWN` | Insufficient evidence | No decision |

## Priority overlap matrix

| ID | Candidate repositories | Observed overlap | Preliminary verdict | Priority | Evidence required |
|---|---|---|---|---|---|
| D-001 | `zcoder` ↔ `zai-coder` ↔ `aicoder` | Autonomous coding/agent runtime, CLI and developer automation | LIKELY_OVERLAP | P0 | Entrypoints, agent loop, tool execution, policy engine, task DB, MCP contracts, tests |
| D-002 | `zcoder` ↔ `zcoder-claude` ↔ `nclaude` | Coding CLI, provider-specific workflows, MCP/skills | LIKELY_OVERLAP | P0 | Provider adapter boundaries, command/API parity, session and billing models |
| D-003 | `zworkforce` ↔ `zdash` ↔ `zjavis` | AI control plane, agent runtime, dashboard, approvals/observability | LIKELY_OVERLAP | P0 | Task lifecycle, durable workers, approval authority, tenancy, audit schema |
| D-004 | `zworkforce` ↔ `zTransgentic` | Agent interoperability, MCP, memory/context/handoffs | SHARED_COMPONENT_CANDIDATE | P0 | Memory model, provenance/trust, MCP tool schemas, transport and auth |
| D-005 | `zworkforce` ↔ `zloop` ↔ `zagents-generator` ↔ `agent-harness-generator` | Agent orchestration, execution loop, generation/harness | LIKELY_OVERLAP | P0 | Runtime vs generator boundaries, worker execution, lifecycle ownership |
| D-006 | `zeaz-platform` ↔ `z-platform` | Platform foundation; z-platform explicitly says extracted incrementally from zeaz-platform | LEGACY_MIGRATION_SOURCE | P0 | Migration manifest, component parity, imports, routes, infra state, rollback |
| D-007 | `zeaz-platform` ↔ `zeaz-web` | Corporate domain and edge/web delivery | COMPLEMENTARY | P1 | DNS/Worker/Pages route ownership, deploy workflows, app catalog contract |
| D-008 | `zeaz-platform` ↔ `zcloud` | Cloud operations UX vs shared Cloudflare/Zero Trust platform | COMPLEMENTARY | P1 | Confirm zcloud remains offline reference cockpit; no duplicate infra executor |
| D-009 | `zwslcore` ↔ `zrouter` ↔ `zworkforce` | Local model/provider routing and AI gateway/control plane | LIKELY_OVERLAP | P0 | Provider catalog, routing policy, secrets, failover, quotas, tenant context |
| D-010 | `zbase` ↔ `cme` ↔ `cmeerp` | Storage/backend/platform primitives vs enterprise application data | SHARED_COMPONENT_CANDIDATE | P1 | Object-storage adapters, tenant/auth, job queue, migration and deployment duplication |
| D-011 | `cme` ↔ `cmeerp` | ERP, commerce, POS, zERP, finance domain | LIKELY_OVERLAP | P0 | Workspace/package inventories, schema/entity overlap, API route parity, deploy target |
| D-012 | `cme` ↔ `zsme` | Accounting, AR/AP, inventory and business finance | LIKELY_OVERLAP | P0 | Ledger semantics, chart of accounts, journal posting, tax rules, tenant model |
| D-013 | `cme` ↔ `zbiz` ↔ `zeaz` | Business/commerce/ERP capabilities | UNKNOWN | P1 | Confirm actual product scope; README for zeaz identifies MooPiew storefront, not generic platform |
| D-014 | `zttato-platform` ↔ `zsp-aitool` | Affiliate/content generation, media jobs, publishing and TikTok/Shopee commerce | LIKELY_OVERLAP | P1 | Content model, publishing workflow, commerce-source adapters, media queue |
| D-015 | `zttato-platform` ↔ `tiktok-shop-bot` ↔ `tiktok-shop-sdk` ↔ `tiktokshop-php` | TikTok Shop integrations | COMPLEMENTARY | P1 | SDK vs bot vs creator publishing product, auth token ownership, webhook and order contracts |
| D-016 | `zLinebot` ↔ `zLinebot-automos` | LINE messaging, CRM, automation and backend workers | LIKELY_OVERLAP | P1 | Messaging adapter, campaign queue, tenant model, delivery state, webhook security |
| D-017 | `zeto` ↔ `zsp-aitool` ↔ `zttato-platform` | AI content generation, scheduling and publishing | LIKELY_OVERLAP | P1 | Canonical content schema, approval/scheduling, channel adapters, asset handling |
| D-018 | `zidp` ↔ `zsecure` | Authentication/session/RBAC/security controls | SHARED_COMPONENT_CANDIDATE | P1 | Ensure zidp is identity authority; zsecure starter should consume OIDC rather than create competing identity |
| D-019 | `zworkforce` ↔ `zdash` | Operations dashboard, agent/task orchestration and monitoring | LIKELY_OVERLAP | P1 | Dashboard-only vs execution authority; avoid two schedulers/worker registries |
| D-020 | `zlms` ↔ `zlms-prod` ↔ `zAcademy` ↔ `zeclass` ↔ `zearn` | Learning, courses, assessments and certification | LIKELY_OVERLAP | P1 | Legacy vs new platform, user/course/assessment schema, migration, retention and tenancy |
| D-021 | `zwallet` ↔ `zpay` ↔ `zeapay` ↔ `zmoney` | Wallet, payment, financial operations | SHARED_COMPONENT_CANDIDATE | P0 | Ledger authority, payment intent, settlement, reconciliation, idempotency, custody boundary |
| D-022 | `zcoin` ↔ `zypto` ↔ `zeazchain` | Digital assets / crypto / chain | UNKNOWN | P1 | Determine product/chain vs SDK vs token/ledger boundaries and legal scope |
| D-023 | `binance-bot` ↔ `zkbtrader` ↔ `zasi` | Trading strategies, execution, analytics or AI trading | LIKELY_OVERLAP | P1 | Broker abstraction, risk manager, order lifecycle, backtesting, store schemas |
| D-024 | `zpay` ↔ `zpay-android` | Payment product and Android client | COMPLEMENTARY | P2 | Confirm Android is client only and API contract is canonical server-side |
| D-025 | `zmovie` ↔ `zneondrive` ↔ `ComfyUI` | AI media generation/rendering and creative workflows | SHARED_COMPONENT_CANDIDATE | P2 | Rendering adapters, model/runtime ownership, job queue, GPU scheduling, asset storage |
| D-026 | `zplay` ↔ `zspin` ↔ `zluna` | Game/simulation mechanics; zluna documents synthetic credits and explicitly excludes real money | UNKNOWN | P2 | Separate game products vs reusable simulation engine; preserve synthetic-credit safety invariant |
| D-027 | `ztemplate` ↔ generated repositories | Governance, CI, agent instructions, security baseline | SHARED_COMPONENT_CANDIDATE | P1 | Template provenance, baseline drift, generated vs locally-owned policy files |
| D-028 | `zsecure` ↔ `zSafeGuard` ↔ `zeye` | Security naming overlap but distinct security starter, safeguard and CCTV stack | UNKNOWN | P2 | Actual source scope; do not infer same product from names |
| D-029 | `zcloud` ↔ `zhelm` ↔ `z-prov` | Cloud operations, Helm deployment and provisioning | COMPLEMENTARY | P2 | Confirm boundaries; shared IaC schemas/runbooks only |
| D-030 | `zLinebot` ↔ `cfc-bot-manager` ↔ `chatrdc` ↔ `zchat` | Messaging/desktop/chat tooling | UNKNOWN | P2 | Distinguish Camfrog automation, LINE integration, chat UI and control plane |

## Explicit non-duplicate boundaries to preserve

| Repositories | Why not to merge by default |
|---|---|
| `zttshop-php` / `tiktokshop-php` / `tiktok-shop-sdk` | SDKs can be language/platform-specific integration packages; compare source before asserting duplicate. |
| `zttato-platform` / `zsp-aitool` | Different commerce sources and product workflows may justify separate SaaS products. |
| `zidp` / application-local auth modules | Central identity provider and local authorization policy are distinct responsibilities. |
| `zbase` / product databases | Shared object storage does not imply shared transactional database. |
| `zlms-prod` / `zAcademy` | Legacy police-training LMS and new academy SaaS may have separate migration/data obligations. |
| `zluna` / real-money wallet/payment products | Synthetic-credit simulator must remain isolated from real-money rails. |
| `binance-bot` / payment and wallet systems | Exchange trading execution and payment/ledger systems have different risk and authorization models. |

## Evidence register: README-level inspection

Selected README documents inspected in this pass:
`zworkforce`, `zsp-aitool`, `zchat`, `zplay`, `zknowbase`, `zluna`, `zcoder`, `ztemplate`, `zai-coder`, `zcoder-claude`, `binance-bot`, `zdash`, `zsme`, `zttshop-php`, `zttato-platform`, `zLinebot`, `zLinebot-automos`, `zneondrive`, `zTransgentic`, `zeto`, `zidp`, `zwslcore`, `zeaz-web`, `z-platform`, `zos`, `zmovie`, `zlms-prod`, `zAcademy`, `zeaz`, `zeaz-platform`, `cme`, `cmeerp`, `zbugs`, `zcloud`, `zsecure`, `zjavis`, `zeye`, `zbase`.

This is a documentation-level evidence set. No source-level pair is marked confirmed duplicate.

## Source-level validation checklist

For each P0/P1 pair, record:

- [ ] Exact default branch commit SHA for both repositories.
- [ ] Git ancestry/fork parent and shared commit history.
- [ ] Tracked source-file SHA-256 comparison (exclude generated, vendored, lockfile-only, media and build output; retain exclusion report).
- [ ] AST/token similarity for Python, TypeScript/JavaScript, Go, PHP, C# and shell where applicable.
- [ ] Dependency manifests and lockfiles (direct/transitive dependency overlap).
- [ ] OpenAPI/GraphQL/Protobuf/MCP contract comparison.
- [ ] Database schema and migration comparison.
- [ ] Docker/Compose/Helm/Terraform and CI workflow comparison.
- [ ] Security boundary comparison: AuthN/AuthZ, tenant isolation, secrets, audit, network egress and destructive actions.
- [ ] Runtime test and migration parity evidence.
- [ ] Canonical owner, consumers, deprecation window and rollback plan.

## Decision log

No merge, rename, archive, deletion, production change, deployment, credential change or source-code edit to any of the 192 inventoried source repositories was performed. This matrix is a proposal for owner review, not authorization to consolidate.
