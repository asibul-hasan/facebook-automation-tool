# Info AidTech: 100-day Facebook campaign

100 owner-approved Bengali posts, each with its own 1080 × 1080 PNG. Publish one per day at **11:00 AM Asia/Dhaka**, December 16, 2026 through March 25, 2027. The owner explicitly requested automatic posting without individual approvals. Engine publishing remains disabled until the handoff checks pass; the campaign's editorial approval does not bypass the deployment gates.

Open [the gallery](index.html) to read every caption, filter topics and inspect the images. [calendar.csv](calendar.csv) contains the complete dated schedule. [content-v1.json](content-v1.json) is the campaign export; the repository's root `content-v1.json` is the engine's source and includes the historical business records too.

## Copy and design

The brief comes from this repository's existing Info AidTech marketing and Aidly PMS content. Four pillars cover growth/search, brand/content, stock/inventory and pharmacy operations. The campaign revisits each topic with different practical angles across four phases. It does not repeat old numerical performance guarantees, invented testimonials, algorithm predictions, medical advice or unverified software promises. Product-related posts invite the reader to check their own workflow in a demo.

The design follows the existing navy/cyan Info AidTech direction. Every image uses the same IA monogram, header, color palette, Bengali typography, spacing, checklist panel and footer. Titles and supporting copy change by topic. HarfBuzz/RAQM shapes Bengali text; Noto Sans handles English and Noto Sans Bengali handles Bengali. The artwork contains no fabricated dashboard results or customer photographs.

`editorial.json` holds all 100 individually written captions as 25 topics with four angles each. Images and dates are deterministic exports, not runtime AI rewrites. The engine reads the committed copy and hashed image; it does not execute the generator or change wording during publishing.

## Rebuild locally

The renderer needs Python 3, Pillow with RAQM/HarfBuzz, and the system Noto Sans/Noto Sans Bengali regular and bold fonts. No browser, credential or publishing API is used by the renderer.

```bash
python3 scripts/build-infoaidtech-campaign.py --start 2026-12-16 --time 11:00 --approve
npm run campaign:verify
npm run content:validate
npm test
```

Run these commands from the repository root. `--approve` is used here under the owner's explicit campaign authorization; omit it for a future unapproved draft. Rebuilding updates the campaign export, root manifest, image hashes, gallery, CSV and contact sheets. Stable IDs prevent rescheduling from creating a second delivery for the same post. Keep the original editorial source and review changed claims; do not regenerate copy automatically at send time.

## Publishing and maintenance

Only the engine consumes these 100 records. They are deliberately absent from the old `posts.json` queue. The legacy queue and original receipt export remain unchanged. The setup-test record `post_001` is archived in the reconciliation record, not replayed.

GitHub Actions cron is best-effort, so 11:00 AM is the intended slot rather than a guarantee of second-exact delivery. The engine has bounded retry windows and refuses overdue catch-up after its configured lateness limit. Inspect failed or held deliveries rather than manually posting a duplicate.

The Page token's currently reported data-access expiry is March 15, 2027 at 3:26:51 AM Asia/Dhaka. The last 12 posts carry `credential_review_required=true` as an advance maintenance marker. Recheck and renew access before expiry; a Page token without a fixed token expiry can still lose access. Do not rotate or expose credentials in this content repository. Use the engine's vault and GitHub publishing environment.
