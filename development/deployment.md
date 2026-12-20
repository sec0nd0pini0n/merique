# Deployment

## Versions
`MAJOR.MINOR.PATCH`. `0.x` and the word beta mean that things can still change. A published version is never replaced: a fault gets a new number.

## Steps
1. Changes are merged to `main` and all checks pass.
2. [Launch checklist](../templates/launch-checklist.md) is complete.
3. The owner approves the release.
4. Tag, release notes and the SHA-256 fingerprint of each file are published.
5. The public version number is changed last, so that nobody is told about a file that is not there.

## Going back
Keep the previous version available. For web apps, test the way back before the first release.

| Product | Published through |
|---|---|
| Second Opinion | GitHub Releases |
| The Football Executive | Not released |
