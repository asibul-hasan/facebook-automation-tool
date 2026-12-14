# Info AidTech Facebook content

This repository holds editorial copy, image assets, schedules and historical receipts for InfoaidTech. [social-publishing-engine](https://github.com/asibul-hasan/social-publishing-engine) validates this content and owns the publishing ledger. Credentials belong to the engine, not this repository.

## 100-day campaign

The owner authorized one automatic Facebook post daily at **11:00 AM Asia/Dhaka**, December 16, 2026 through March 25, 2027, without individual approvals. The campaign has 100 unique captions and 100 consistent navy/cyan 1080 × 1080 images. Publishing is gated by the engine's handoff checks.

- [Browse all images and captions](campaigns/infoaidtech-100-days/index.html).
- [Download the complete schedule](campaigns/infoaidtech-100-days/calendar.csv).
- [Read the campaign brief and rebuild instructions](campaigns/infoaidtech-100-days/README.md).

`content-v1.json` is the engine input: 32 historical business records plus the 100 approved campaign posts. Each image has a repository path, MIME type and SHA-256 checksum. The engine pins a Git commit, preserves approved copy and records outcomes in its own database.

## Validate changes

```bash
npm ci
npm test
npm run content:validate
npm run campaign:verify
```

The campaign generator is a local editorial tool. The engine never executes scripts from this repository. Use the installed ai-writing-signs skill when writing content, and verify factual claims before publication. The campaign avoids the unsupported performance guarantees and made-up statistics found in some older drafts.

## Historical records

`posts.json` and `publishing-history/facebook.json` preserve the legacy queue and original migration export. Do not add the new campaign to that old queue or replay published records.

[publishing-history/reconciliation-2026-12-15.json](publishing-history/reconciliation-2026-12-15.json) records the verified replacement receipt for the boosting post and the retirement of a non-editorial setup test. The test's unavailable object is not treated as verified publication or asserted deletion. Its original records remain archived.

The old `scheduler.yml` job publishes to Facebook and can cross-post to LinkedIn/Instagram. It remains a rollback artifact and must be disabled before the engine owns Facebook. The separate manual LinkedIn workflow is independent. Track the exact cutover state in the engine's handoff record; never run both Facebook publishers for this Page.

Haptic is a separate Page. It receives none of this repository's content, history or credentials.
