# Engine integration preparation

Project: facebook-automation-tool. Git identity: asibulhasan23@gmail.com. The user confirmed this repository for automation with social-publishing-engine on December 15, 2026.
The clean local main checkout was fast-forwarded to remote commit 384a195eea10aee0271cc19cfab9012d1d153dd8 before conversion. The old local file had 12 stale unpublished flags; the remote queue marks all 33 records published. Preserve that current history.
Prepared content-v1.json holds the 33 source records with approval disabled for migration review. publishing-history/facebook.json exports their recorded Facebook receipts. No Haptic target is assigned to this content.
The new content validation workflow checks the versioned manifest without page credentials. The existing Facebook/LinkedIn publishers and schedules are unchanged and remain authoritative until an approved cutover.
FACEBOOK-ENGINE-SETUP-01: the user approved the prepared non-live setup, including main commits/pushes to both named repositories and validation Actions. Four validator tests and the 33-record manifest passed locally. No old publishing workflow was changed.
Pending: review the manifest and receipts, provision an engine-specific database and verified Page credentials, import history, validate fresh scheduled content, and approve exclusive publisher ownership before enabling the engine.

100-day campaign and receipt reconciliation, December 15, 2026:
- User authorized automatic daily posting at 11:00 AM Asia/Dhaka without per-post approval. Prepared 100 approved captions and 100 consistent 1080x1080 PNGs, December 16–March 25, with gallery, CSV, editorial source and reproducible Pillow/HarfBuzz renderer.
- Added the campaign only to content-v1.json, never the legacy posts.json queue. Original legacy queue bytes and publishing-history/facebook.json are preserved.
- Reconciled the boosting content to verified InfoaidTech object 115692601520788_1064835993272750, created November 5; API copy matches the source plus the old publisher's appended link footer. The original conflicting receipt remains in the migration export and reconciliation audit.
- Retired post_001 from the active manifest as a non-editorial setup fixture with an example.com link. Archived its original records; API and BrowserOS could not load it. No claim is made that it was deleted or verified published, and it must never be replayed.
- Engine ownership handoff and activation are managed from social-publishing-engine. The old scheduler also cross-posts to LinkedIn/Instagram; retiring that combined scheduler pauses those automatic cross-posts while leaving the separate manual LinkedIn workflow available.
