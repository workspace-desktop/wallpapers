# Wallpapers for Workspace

## Releases

Before you release a new version, write a post for the news site and wait until Silas merges it.
The guide is RELEASES.md in https://github.com/workspace-desktop/blog. That repository is private, so only maintainers and their agents can read it.

- The merged pull request in `blog` is Silas's approval, for exactly the commit it names. Without it, do not push a version tag or publish a release. Never merge that pull request yourself.
- `pnpm -s approved <repository> <tag>` in `blog` prints that commit. If it ends with any error, there is no approval, so do not release.
- Every version needs this, also an alpha or a beta.
