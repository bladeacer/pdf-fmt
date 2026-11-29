# Configuration

## Context

The 0.8.3 sample config mixed example settings with real defaults. It carried
legacy locale values and an ASCII-only filter that dropped Chinese text.

## Decision

- Validate locale values as BCP 47 tags. Accept `off` and reject legacy values.
- Keep `auto_detect_script` opt-in so an explicit locale always wins.
- Put protected words in `ignore_locale_strings`, keyed by locale. Keep the bare
  list form for existing user configs.
- Apply suggestion categories from `auto_apply`: variant on, grammar and style
  off.
- Ship `pdf-fmt.yaml` with no-op defaults. Examples stay in comments.
- Add defensive schema checks in a later release, not in the loader today.

## Consequences

- Copying the sample config does not change built-in behaviour.
- Users can override curated variant pairs without editing code.
- A malformed value still falls back instead of stopping the CLI today.
