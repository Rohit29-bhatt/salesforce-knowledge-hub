# Initial release — 2026-12-13

## Delivered
- 125 topic entries across Engagement, Agentforce, Marketing Cloud Next, Data 360 and integrations.
- 36 concise AMPscript function references included in the above total.
- 30 guided projects with task, related steps, synthetic data or scenario, acceptance criteria and test ideas.
- 500 original structured practice prompts generated from 125 topics (4 question types per topic); 16 separately authored scored multiple-choice questions.
- Data-driven navigation, full text keyword search, local bookmarks, completion, notes, light/dark, responsive CSS, visual process diagrams, code copy.
- Limited SQL, salutation, journey, identity and API payload simulation.
- Troubleshooting, learning paths, source registry (33 source URLs), release references, monitoring workflow and coverage inventory.
- Source change monitoring with checksum, pending queue, GitHub commit and same-run Pages deployment.

## Tests
- Python schema validation: passed.
- Five monitor fixture tests: passed (initial discovery, repeat/idempotency, changed page/added link, RSS parsing, blocked shell/host checks).
- JavaScript syntax and Node VM render/simulation tests: passed.
- Browser E2E: not run successfully; Chromium executable absent in environment. Script provided for later use.
- Salesforce sandbox execution: not performed.
- Live GitHub Actions deployment: not performed.
- Live Help release page returned insufficient text in this environment (likely JavaScript-rendered). Registry URLs were located by web search; RSS fallback is also included.

## Pending
- Exhaustive feature coverage for every studio, activity, field, setting, API, function, connector and licensing option.
- Exact verified org navigation, genuine screenshots, full reference catalogs, end-to-end tenant tested examples and deep enterprise integrations.
- Expanded quizzes/exams, code playground beyond restricted simulations, future releases and enrichment.
- No paid AI required; new topics detected automatically but detailed tutorial writing requires periodic manual enrichment.
- Coverage tracker intentionally marks all module families partial.

## Version 2 — Explanation-first update (2026-12-13)
- 132 topics: 62 detailed tutorials with six sections, 36 expanded AMPscript function references, and 34 quick references still pending deeper treatment.
- 7 new topics added: Send Log, Transactional Messaging API, Data Graphs, LookupOrderedRows, UpsertData vs UpsertDE, source-qualified keys and action authorization.
- 528 interview/practice prompts, 30 projects and 16 graded MCQs.
- Worked synthetic data tables, improved code samples, visible lesson depth labels, dynamic table of contents.
- All 125 original IDs, projects, quizzes and existing notes/bookmarks storage keys preserved.
- Source-linked examples are not live-tenant tested. No genuine Salesforce screenshots; actual browser end-to-end test unavailable in the execution workspace.
- Validated schema and rendering for every 132 topic, JS syntax, existing SQL simulator and 5 documentation monitoring unit tests.
- For existing deployments, replace only assets/app.js, assets/style.css, data/library.json and PROGRESS.md. Preserve data/updates.json and the existing workflow. Do not rerun scripts/seed.py over expanded content.

## Version 3 — cumulative explanation expansion (2026-12-13)
- 144 entries: 108 detailed walkthroughs, 36 expanded function references, zero remaining quick-only entries in the existing catalog.
- Expanded all 34 quick-only topics from V2, and added 12 more technical lessons, including separate journey wait activities, date entry, enterprise contact deletion, async REST row processing, Content Builder assets, date windows, data extension types, Data 360 actions and cost controls, campaign QA and Agentforce fault testing.
- 34 practical projects, 576 structured interview/practice prompts and 24 separately authored graded MCQs.
- All earlier IDs, saved-progress storage keys, projects, practice prompts and quiz questions preserved. Existing release monitor files and accumulated updates are not part of this patch.
- Schema, syntax, Node lesson rendering (all 144 lessons), existing simulation and monitor fixture tests passed; genuine screenshots, live org execution, live GitHub Actions deployment, and browser end-to-end validation remain unverified.
- Coverage is broader but not exhaustive. No automated AI tutorial generation is claimed: the existing scheduled monitor detects changes and queues editorial enrichment. Salesforce tenant/usage charges, where applicable, are separate from free GitHub Pages hosting.
- This patch contains the V2 changes too. Users on V1 can install it directly without first applying V2.

## Version 4 — feature-level tutorials (2026-12-13)
- 161 entries, with 125 detailed walkthroughs plus 36 expanded function references. Added 17 technical lessons covering Next native and embedded forms, consent modeling, Account Engagement consent alignment, Agentforce service-user access, Testing Center and deployments, Data 360 identity rule logic, matching modes and diagnostics, AMPscript mutation contexts, CRM lookups and HTTP retrieval, Journey tracking joins, and unsubscribe processing.
- 40 practical projects, 644 structured interview prompts and 34 authored graded MCQs. All prior topic IDs, practice prompts, projects and quiz questions retained.
- Four lessons now include labeled links to official illustrated Trailhead walkthroughs. These are actual Salesforce-hosted visual references, not embedded screenshots or fabricated product UI.
- No change to monitor state, source registry or workflows; no new runtime dependencies or paid APIs. Examples and UI labels are source-linked but not tenant-tested. Complete feature/API coverage remains partial.

## Version 5 — Engagement feature-level expansion (2026-12-13)
- 181 entries: 145 detailed walkthroughs and 36 expanded function references, zero quick-only entries. Added 20 tutorials on sender/delivery profiles, RMM/SAP, journey types and splits, Salesforce entry events, import and blank-file behavior, verification, bounce and Not Sent reporting, changing SQL suppression counts, MobileConnect and MobilePush.
- 47 practical projects, 724 structured interview prompts and 48 authored multiple-choice questions. All earlier IDs, projects, prompts and quiz questions retained.
- Added interactive import mode/blank-file and Decision Split priority simulations. They run entirely offline with fictional rows, not in a Salesforce runtime. Added official illustrated SAP setup reference link.
- Schema, JavaScript syntax, all 181 lesson render templates, simulator tests and five documentation-monitor fixture tests passed. Genuine embedded screenshots, browser E2E, tenant testing and live GitHub deployment remain unverified.
- All prior patches included. No monitoring state/workflow changes; automated source detection remains separate from manual tutorial enrichment. No paid runtime dependencies. Full A–Z feature coverage still partial.

## Version 6 — Developer technical expansion (2026-12-13)
- 202 entries (166 detailed walkthroughs, 36 expanded function references), 53 projects, 808 structured practice prompts, 60 graded MCQs.
- Added 21 lessons covering SSJS data operations, JSON and HTTP requests, WSProxy create/update/perform, OAuth token lifecycle, ENS callback/signature flow, CloudPages input/security, reusable AMPscript content, JSON rowsets, Iif and email-format validation, enterprise subscriber / BU unsubscribe / complaint views and SQL null-safe suppression.
- Corrected earlier suppression guidance to emphasize the documented Enterprise scope of _Subscribers and parent-only _BusinessUnitUnsubscribes; no unverified automatic reactivation claim.
- Added two more offline labs (SQL null suppression and JSON schema checks), for nine total, and a link to the official ENS sequence diagram. No credentials, paid APIs, service endpoints or backend are deployed by the site.
- Content schema, JS syntax, all 202 lesson templates, simulator tests, offline HMAC example and five monitor fixtures passed. All previous IDs, practice questions, projects and quiz entries retained. Live Salesforce execution, full real browser test and live GitHub deployment are not verified. Complete API catalog and A–Z platform coverage remain partial; genuine embedded Salesforce screenshots pending.
- Cumulative patch includes every earlier content/interface change. Existing updates.json, source registry and workflows preserved.

## Version 7 — Cross-cloud and Data 360 expansion (2026-12-13)
- 223 entries (187 detailed walkthroughs, 36 expanded function references), 61 projects, 892 interview/practice prompts and 75 graded MCQs.
- Added 21 feature-level tutorials: Ingestion API schema and streams, bulk and streaming jobs, partial updates, real-time graph ingestion, Query API V3, transforms and calculated insights, native Next email campaigns and flows/experiments/edition checks, Agentforce Flow and invocable Apex, prompt and retriever configuration, subagents, MuleSoft API-led architecture and cross-cloud activation reconciliation.
- Two offline labs added (11 total): order aggregation and segmentation, and timestamp-aware partial-update simulation. Coverage tracker now displays actual published counts by platform/category; it does not claim percentage of all product features.
- Source registry expanded from 33 to 42 entries with 9 newly selected official documentation URLs. Existing IDs and URLs are unchanged. Monitor script/workflow and accumulated data/updates.json are preserved. The new registry should be installed along with the content update (merge if you independently customized it).
- Schema, JS syntax, all 223 lesson render templates, simulation checks, registry URL/ID validation and five monitoring fixtures passed. Five more illustrated/visual official guide links added. Live endpoint calls, Salesforce org/Apex execution, real browser E2E and deployed GitHub scheduled monitoring remain unverified. No embedded genuine Salesforce screenshots. Coverage remains partial; source-detected updates require manual detailed tutorial enrichment. All previous content IDs and browser storage keys maintained.

## Version 8 — Additional platform families and catalog discovery (2026-12-13)
- 243 entries (207 detailed walkthroughs, 36 expanded function references), 69 projects, 972 interview/practice prompts, 90 graded MCQs.
- 20 new tutorials on Marketing Cloud Personalization Sitemap, content zones, catalog/event processing and recommendation recipes; Intelligence mapping, reporting and weighted KPIs; Engagement WhatsApp and Unified WhatsApp transfer; custom journey activity architecture, Postmonger, bindings, JWT/retries; Package Manager and external campaign migration/cutover.
- Two new offline labs (13 total): weighted KPI calculation and recommendation exclusions. Added one illustrated official WhatsApp guide link.
- Expanded the registry from 42 to 50 sources, including an AMPscript catalog index. Enhanced the existing monitor with a catalog mode to extract official function reference links, skip authored sources where URL matches, deduplicate and queue uncovered items. A baseline catalog discovery is not a newly released feature. New links are searchable in the existing pending content flow. Detailed tutorial writing remains manual. Live catalog parsing against Salesforce/GitHub runner remains unverified; blocked/unrecognizable responses are reported, not treated as success.
- Eight Python monitoring fixture tests, content validation, JS syntax, all 243 lesson render templates and all simulator tests passed. No live Salesforce, GitHub deployment or full browser E2E validation. Genuine embedded Salesforce screenshots and exhaustive feature coverage pending.
- Cumulative patch also includes scripts/check_updates.py and tests/test_catalog.py, in addition to the updated assets and data registry. Existing data/updates.json and GitHub workflow are unchanged. All prior content IDs and local progress keys preserved. No paid runtime services added.

## Version 9 — 2026-12-13
- 261 total entries (225 detailed tutorials and 36 reference-format lessons); 18 new expanded entries, including AMPscript compatibility and account security.
- 75 projects, 1,044 practice prompts, 102 separately scored MCQs, 13 browser-local simulation labs.
- Eight ordered role-based study routes with completion counts and expand/collapse; original suggested routes, not official certification blueprints.
- 53 registered monitoring sources, including Audit Trail, security settings and Key Management. V8 catalog discovery remains; monitor detects references and queues them rather than composing full lessons.
- Python schema validation, Node syntax and VM rendering for all 261 entries plus learning-track assertions, eight monitor fixture tests passed. No tests in a live Salesforce tenant or actual GitHub workflow deployment.
- Real in-product screenshots not added to this release. Prior official visual walkthrough links and conceptual diagrams retained. Remaining coverage remains partial.

## Version 10 — 2026-12-13
- 279 topics, including 243 full six-section tutorials and 36 reference-format lessons. Adds 18 CRM/Marketing Cloud Connect tutorials, including three CRM AMPscript function lessons.
- 83 projects, 1,116 practice prompts, 116 scored MCQs, 14 offline simulations, nine ordered learning paths.
- Added connection setup, sync/child BU staging, CRM keys and lead conversion, Salesforce Data/Campaign events, object updates, IER, dual-system opt-out, multi-org and recovery. Links to official screenshot walkthroughs for package, handshake and sync.
- 60 registered monitoring URLs; existing automated catalog discovery and release monitor preserved.
- Prior content preserved. Python schema validation, JavaScript syntax, Node VM render for all 279 topics, new simulator behavior/UI action checks, and eight Python monitor fixture tests passed.
- No licensed Salesforce tenant or live GitHub deployment available; write samples are intentionally nonexecuting, diagrams original, official screenshot walkthroughs linked rather than embedded. Coverage tracker still lists gaps.

## Version 11 — 2026-12-13
- 298 topics: 262 six-section tutorials and 36 reference-format lessons. Adds 19 new deliverability, sender administration and reporting SQL tutorials.
- 91 guided projects, 1,192 practice prompts, 133 scored MCQs, 15 offline labs, ten learning paths, 65 registered monitoring sources.
- SAP planning, DNS, SPF/DKIM/DMARC, IP selection and staged warming, sender/classification, reply handling, delayed confirmed bounces, Held governance and CC attribution.
- New SQL examples for bounded SMTP reason excerpts, domain/category counts, recipient-send-grain bounce rate and per-link clicks. Three SQL grain tests run against synthetic SQLite data; not SFMC SQL runtime verification.
- DMARC simulator evaluated all 16 logical input combinations and tested UI action. Python schema, JS syntax, Node VM render of all 298 topics, 11 Python tests passed. Prior lessons and exercises preserved.
- Official screenshot walkthroughs linked for SAP, sender profiles and RMM. No live SFMC tenant, DNS changes, GitHub deployment or newly embedded genuine screenshots; monitoring queues references rather than writing complete tutorials. Coverage remains partial.
