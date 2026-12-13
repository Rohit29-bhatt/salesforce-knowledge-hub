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

## Version 12 — 2026-12-13
- New in-lesson Types and variants section: 126 independently explained variants across 20 existing lessons. Each includes simple explanation, technical behavior, configuration/validation, concrete example and caution. Coverage tracker lists type-enriched lessons, and full-text search includes those details.
- Types include all eight official DE data types, DE construction/purpose, cardinality, entry/re-entry, splits, waits, SQL and import actions, automation triggers/activities, content blocks, statuses and bounce categories, publication/suppression, LogUnsubEvent scopes, OAuth package/integration types, Data 360 DMO categories and match precision, marketing-oriented Next flows and Agentforce action implementations. Selected catalogs are substantial, not exhaustive for all Salesforce editions.
- 8 new advanced developer tutorials: preference center and validated request design, LogUnsubEvent scope, SSJS error behavior, bounded pagination, context/delete governance, TreatAsContent and URLEncode.
- 306 topics (270 full tutorials, 36 reference-format), 97 projects, 1,350 original practice prompts, 149 scored MCQs, 15 offline labs, 11 learning paths, 67 registered monitoring sources.
- Previous authored lesson fields, exercises and progress mechanisms preserved; official references enriched. Local schema, Node syntax, all 306 renderer checks, 126 type variant checks and 11 Python tests passed. Optional browser smoke attempted but Chromium executable missing in environment; no browser run, real org runtime or GitHub deployment verified.
- Original diagrams and existing official screenshot links retained; no new embedded genuine screenshots. Preference center is a technical implementation design; production authentication/token/consent mechanism requires authorized org integration. Monitor still queues source changes and uncovered references rather than autonomously authoring tutorials.

## Version 13 — 2026-12-13
- Added a dedicated Deep-dive handbook navigation and 13 original long-form chapters within existing lessons. 64 new sections, 49 worked/comparison tables, 13 process diagrams, 13 configuration walkthroughs, six code/request blocks, 26 case-study answers and related lesson links. Approximately 11,300 words including table cells, headings, code, steps and revision material.
- The fictional BluePeak Skills scenario connects BU and permissions, DE and identity design, eligible latest enrollment SQL, safe automation, email construction and personalization, Journey Builder, deliverability, reporting, APIs, Data 360, Marketing Cloud Next and Agentforce. It was written independently; reference document consulted only to assess teaching depth and organization.
- 306 topics (270 full tutorials and 36 reference-format), 126 individually explained types across 20 lessons, 97 projects, 1,376 practice prompts, 149 scored MCQs, 15 offline labs, 11 learning paths and 67 monitored sources. No previous authored material removed.
- Validated 306 renderer templates, handbook routes/tables/links, SQL sample results on synthetic SQLite data, schema and monitor regression tests (14 Python tests); V12 preservation independently compared.
- Optional Chromium browser smoke attempted but browser executable missing. Actual Salesforce runtime, production permissions, GitHub deployment, live monitoring, and embedded genuine screenshots remain unverified or pending. Monitor detects documentation changes and queues references rather than autonomously writing verified full chapters. The 13 chapter upgrades are not an exhaustive treatment of all 306 topics.

## Version 14 — 2026-12-13
- 18 new detailed AMPscript tutorials (19 newly linked index functions including the paired impression-region functions). 324 total topics, 288 detailed walkthroughs, 36 reference-format lessons; 13 handbook chapters and 126 types/variants retained.
- 152 alphabetical index entries recorded as a compatibility snapshot from Salesforce's official AMPscript index (WAT and WATP are grouped as one entry). 90 entries linked to existing individual/paired lessons of varying depth, 60 awaiting detailed lessons, two historical classic content-area functions. Category, name, coverage and Next compatibility filters; source index link. This is an inventory, not an exhaustive finished function textbook.
- New tutorials: Domain, IsPhoneNumber, FormatCurrency, StringToDate, LongSfid, QueryParameter, Redirect, LookupRowsCS, LookupOrderedRowsCS, DataExtensionRowCount, ClaimRow, ClaimRowValue, ExecuteFilter, ExecuteFilterOrderedRows, ContentBlockByName, ContentImageById, ContentImageByKey, Begin/EndImpressionRegion. Includes context, syntax, fixture results, safe QA boundaries, troubleshooting and review. Five guided projects added.
- 102 projects, 1,412 practice prompts, 167 MCQs, 15 offline labs, 12 learning tracks, 67 monitored sources. Existing official AMPscript function catalog monitor retained. The compatibility snapshot itself is manually authored; monitor queues new documentation/links, does not autonomously update the complete tutorials or verified compatibility matrix.
- Validation, Node template/route/filter tests for all 324 lessons, V13 preservation and 17 Python tests passed. Browser binary missing; no live browser or Salesforce org execution, GitHub deployment, or live monitor run verified. Genuine screenshots remain pending.

## Version 15 — 2026-12-13
- 29 new function lessons, including all nine SOAP API object construction/invocation functions, HTTP POST variants, JWT, legacy hashes, XML processing, barcode formats, file attachments, form options, output handling, job metadata, MobileConnect attributes and other utilities.
- 353 total topics (317 detailed walkthroughs, 36 reference-format lessons); 13 deep handbook chapters and 126 previously explained types/variants preserved.
- AMPscript inventory now has 152 alphabetical index entries plus one supplemental official reference (HTTPPostWithRetry), 119 linked to lessons, 32 pending, two historical. Compatibility remains a dated snapshot. Several documented inconsistencies are marked for tenant verification: HTTP response variable mappings, RequestHeader index vs HttpRequestHeader function-page spelling, and XML error flag behavior.
- Added six guided QA projects and learning track, 58 original practice prompts and 29 MCQs; totals 108 projects, 1,470 practice prompts, 196 MCQs, 15 offline labs, 13 tracks, 68 monitoring sources. Existing monitor still detects/queues reference changes, not autonomous tutorial writing.
- 22 Python tests (including fixture hashes, XML structure, nonexecuting write examples and supplemental coverage) plus Node renderer and route tests for 353 lessons passed. V14 content preserved. Examples are illustrative; destructive calls are commented out, HTTP uses intentionally nonresolving endpoints. Salesforce tenant execution, real API response handling, deployed Pages, live monitor runs and browser rendering not verified. Chromium binary remains absent. Genuine embedded screenshots pending.

## Version 16 — 2026-12-13
- Closed the remaining 32 active/legacy documented index entries with 25 new individual or grouped technical lessons, including the two already flagged retired Classic Content functions. All 152 alphabetical index entries plus supplemental HTTPPostWithRetry now link to lessons (151 listed active/legacy lesson entries, 2 historical migration entries; 0 pending in this snapshot). This is complete link coverage of this snapshot, not exhaustive mastery of every function in every runtime, edition or release. Grouped modules explicitly cover each named signature, context, expected result and cautions.
- Remaining subjects covered: MobileConnect MO message parser and MMS media; custom conversation create/next/end; employee/enterprise authenticated Microsites; historical content and social sharing migration; WAT/WATP; all nine listed Microsoft Dynamics CRM integration functions. Legacy references are distinguished from recommended new configurations. Mutation examples are intentionally disabled.
- Added a long-form, six-section consent-aware MobileConnect handbook case study, with a synthetic course and schedule state model, 5 detailed comparison/test tables, QA walkthrough and revision questions. 14 handbook chapters / 70 sections now.
- Totals 378 topics (342 detailed walkthroughs, 36 reference-format lessons); 115 projects, 1,524 practice prompts, 221 MCQs, 15 offline labs, 14 tracks, 70 monitoring sources. Existing 126 individually explained types and all previous content preserved. Two additional source pages monitored.
- Schema, all 378 Node-rendered lesson templates, catalog closure, historical migration links, handbook and 26 Python tests passed. Offline fixture checks do not execute real AMPscript or CRM calls. No licensed runtime, actual browser binary, live GitHub deploy or monitoring run verified; real embedded screenshots remain pending. The automatic monitor detects documentation changes and queues references, not independently authoring verified tutorials. Compatibility is a dated snapshot; further source additions and depth expansion remain necessary across the full Salesforce ecosystem.
