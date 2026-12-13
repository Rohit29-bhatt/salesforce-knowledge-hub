# Salesforce Knowledge Hub

A static, no-mandatory-cost personal Salesforce learning website. Covers Engagement, Agentforce, Marketing Cloud Next, Data 360 (formerly Data Cloud), and integrations. No API keys, external database, backend, npm installation or paid AI.

## Start here — upload and publish using GitHub only

1. Download the ZIP and **extract it**. Do not upload the ZIP itself.
2. Go to https://github.com/new. Create a **public** repository named `salesforce-knowledge-hub`. Use the default main branch. You may create it with a README first to initialize main.
3. In the repo open **Add file → Upload files**. Upload the **contents** of the extracted folder, not the containing folder. At the root you should see `index.html`, `assets`, `data`, `scripts`, `tests`, `README.md`, and `.github`. Commit to main. GitHub web upload may omit hidden directories; use your system's show hidden files option. If the workflow is missing, use **Add file → Create new file**, enter `.github/workflows/pages.yml` as the entire filename, then paste the supplied workflow as-is and commit. There is no code to write.
4. Go to repository **Settings → Pages → Build and deployment → Source**, choose **GitHub Actions**, not “Deploy from a branch”. The provided workflow deploys the website itself.
5. Go to **Settings → Actions → General**. Ensure Actions are allowed and under Workflow permissions select **Read and write permissions** if available. Save. If an organization blocks write permissions, use a personal public repo or ask the organization admin.
6. Go to **Actions → Monitor Salesforce and publish Pages → Run workflow → main → Run workflow**. If you cannot see Run workflow, confirm the workflow file is on the default main branch. This first run performs monitoring, validation and deployment.
7. Wait for the build and deploy jobs to finish. In **Settings → Pages**, open the published website URL (normally `https://YOUR-USERNAME.github.io/salesforce-knowledge-hub/`).
8. Open **What's new** in the website. Look at the status of each source. Check the GitHub Actions logs and the `data/updates.json` commit. A blocked or failed source is explicitly recorded, not treated as a verified update.

You do NOT need Vercel, Supabase, an AI API, a credit card, npm, a custom domain, or a Salesforce account just to read this site. GitHub Pages is available for public repositories on GitHub Free. Standard public-repo Actions runs are generally free subject to GitHub policies/limits; do not enable paid runners or paid services. Salesforce product labs themselves may require licensed or authorized org access.

**Your repo is public.** Do not upload client data, company assets, screenshots containing confidential information, credentials, or identifiable personal information. Personal learning progress, notes, bookmarks and theme stay in browser local storage and are not synced across devices. Clearing browser storage removes them.

## How automatic updates work

- Scheduled daily at 01:37 UTC (07:07 IST), not an exact execution guarantee. You can manually run it anytime.
- The Python standard-library monitor uses a registry of official source URLs and two publicly listed Salesforce RSS feeds. It checks robots.txt, restricts requests to official hosts, refuses cross-host redirects, limits size/time, and hashes cleaned page text.
- Release pages are analyzed for qualifying release-note links; newly discovered links are classified as baseline discovery or newly discovered, not automatically claimed as newly released. Changed documentation is recorded as a change candidate. The website exposes a source link and a pending expansion queue, with pending items included in search.
- It preserves previously authored topics and never overwrites technical tutorials. It commits only update metadata back to main and deploys the same run, avoiding reliance on a recursive push trigger.
- First run establishes baselines. Subsequent runs compare hashes. The four preseeded editorial release references are separate from automated discoveries.
- No AI service is used. The monitor cannot reliably produce expert-level original articles, validated implementation steps or real screenshots from raw HTML. It also cannot infer complete availability/deprecation dates solely from a text change.
- Some Salesforce pages may be blocked, JS-rendered, access-controlled, rate-limited, or have changed URLs. The monitor will log skips/failures and not bypass restrictions. Its extraction heuristic can miss features or see irrelevant page changes. Source permissions and terms must be respected; disable sources that are not permitted for automated checking.
- GitHub can disable scheduled workflows in public repos after 60 days of inactivity, and scheduled runs may be delayed. Re-enable under Actions if needed. Check periodically.

## Updating detailed learning content

The whole library lives in `data/library.json`. It contains topics, projects, questions, quizzes and remaining-coverage inventory. Navigation and search are generated from this file; adding a correctly structured topic does not require changing the website code.

Ask your preferred AI to expand items in `data/updates.json` using verified official documentation, explain new features with examples and tests, then update `data/library.json` and upload only changed files to GitHub. Do not copy whole Salesforce pages. Keep title, source, platform, status, source date and testing limitations correct.

`scripts/seed.py` is the initial authoring script and can regenerate the starting content. **Do not run it over a manually expanded library** unless those changes are also reflected in the seed script. It is not used by scheduled updates.

Suggested continuation prompt:
> Read data/library.json, data/updates.json and PROGRESS.md. Expand the pending topics with source-verified, detailed technical walkthroughs and acceptance tests. Preserve existing entries and IDs. Add new topics in the same schema and update the coverage inventory. Never invent UI screenshots or exact steps, never overwrite tutorials with short summaries, and run the validation tests. Return the changed files only.

## Troubleshooting GitHub

| Symptom | What to check |
|---|---|
| 404 | Pages Source must be GitHub Actions, workflow deployment must be green, repo URL/path correct. |
| Cannot see Actions workflow | Confirm file path exactly .github/workflows/pages.yml and main is default branch. |
| Pages setup fails | Select GitHub Actions as publishing source and rerun workflow. |
| Push permission denied | Enable read/write token permission; check main branch protection and repository policy. |
| Source skipped/failed | Check What's new and workflow log. Do not bypass robots or authentication. Registry may need a verified replacement. |
| Website shows old data | Review latest deployment job; hard refresh. |
| Blank data / opened ZIP directly | Open via GitHub Pages, not file://; or use a local HTTP server. |
| GitHub scheduled job not running | Re-enable workflow, ensure default branch and check repository activity. |

Official GitHub documentation:
- https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
- https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows

## Optional local test (not needed for upload)

If you already have Python, run from the extracted folder:
```
python -m http.server 8000
```
Open http://localhost:8000. Run these developer checks if Python and Node are available:
```
python scripts/validate.py
python -m unittest discover -s tests -v
node --check assets/app.js
node tests/test_app.cjs
```
A separate optional `tests/browser_test.py` requires Playwright and a working Chromium executable. It was not successfully executed in the build environment because Chromium's executable was missing. It is not needed for website hosting.

## Scope and limitations

This is a substantial initial release, **not yet an exhaustive encyclopedia**. It contains 125 source-linked lessons/reference entries (36 short AMPscript function references), 30 project walkthroughs, 500 topic-derived practice prompts (4 per entry), 16 scored MCQs, and visual learning diagrams. The projects reuse relevant tutorial steps with separate task and acceptance criteria; they are guided exercises rather than 30 independently executed implementations.

Actual Salesforce screenshots are not included: diagrams are explicitly labelled as illustrative and the actual platform environment was unavailable. Examples, navigation guidance, permissions, product availability and code have not been tested against a real tenant. Official reference URLs were located through public search, but individual claims and every function signature were not independently audited. Some sources are broad documentation links. Use a sandbox and current official references before production. SQL lab is a constrained interpreter, not SFMC SQL Server; AMPscript, identity, journey and API tools are specific offline simulations. No general SSJS runtime, semantic AI search, private login, live API exploration, synchronized multi-device progress, or full certification exams.

See `PROGRESS.md` and the website's Coverage tracker for pending topics, and use the source registry to verify release information. Neither a live scheduled GitHub run nor a live Pages deployment was performed from this workspace.

Independent educational resource; not endorsed by Salesforce. Salesforce product names are used descriptively.
