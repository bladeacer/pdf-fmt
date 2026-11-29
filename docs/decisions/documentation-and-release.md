# Documentation and release

## Context

Documentation lived in one README with stale links. One root changelog mixed
all versions. Releases were drafted by hand. The vendored SimpleEnglish skill
supplies the house style.

## Decision

- Use concise technical prose with British spelling. Ban em dashes and check
  them with `make docs-check`.
- Keep one Markdown file per version in `docs/changelogs/vX.Y.Z.md`.
- Generate `docs/changelogs/index.md` with `make changelog-index`. Run the
  target inside `make check`.
- Publish releases automatically from tagged versions. Link the release body
  to the matching changelog file.
- Record architecture choices under `docs/decisions/`. Keep `plan.md` for
  remaining work only.

## Consequences

- Documentation checks cover every Markdown file, including generated files.
- A tag without its changelog fails the release job.
- A manual edit to the changelog index is overwritten on the next check.
