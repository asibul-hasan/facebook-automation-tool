# Facebook automation content repository

Project: facebook-automation-tool. Repository owner: asibul-hasan. Expected Git email: asibulhasan23@gmail.com. The user explicitly identified this repository for integration with social-publishing-engine.
Read .agent/project.yaml and .agent/STATUS.md before development. No production server is registered here. Preserve existing posts, assets and published history.
main is the default branch. Do not commit directly to main without explicit authorization. Do not invent new repository or branch names; use user-specified names or ask when one is required.
content-v1.json is the prepared versioned editorial source. publishing-history/facebook.json contains a migration receipt export, not a new queue. Never replay records already published or copy them to Haptic.
The existing scheduled publisher remains active pending an approved ownership handoff. Do not enable a second publisher for the same Page or disable the old one without the cutover plan's approval.
Keep credentials in the project vault; never print or commit real environment values. Existing .env.local and GitHub secrets do not establish permission to move tokens into another project.
Use the installed ai-writing-signs skill when drafting or editing content/posts. Preserve facts, Bengali and approved brand voice. Suggested edits return through approval before publication.
Checks: npm run content:validate and npm test. The engine performs the complete runtime contract and target validation before publishing.
