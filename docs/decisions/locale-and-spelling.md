# Locale and spelling

## Context

Release 0.8.3 supported `en-US` and `en-UK` through breame. That library is
stale and maps some words to archaic forms. The target locales became `en-US`,
`en-GB`, `zh-CN`, `zh-HK` and `zh-TW`. Chinese has no word boundaries, so word
correction needs a language model.

## Decision

- Use BCP 47 tags. Reject `en-UK` and `none` with a major version break. Use
  `off` to disable locale handling.
- Read OS Hunspell dictionaries first. spylls parses `.aff` and `.dic` files in
  pure Python. Plain `.dic` word lists come next.
- Use codespell en-GB and en-US pairs as the bundled source of variants. spylls
  supplies its `en_US` dictionary when the OS has none. Both libraries are pure
  Python, so musl systems need no native wheel.
- Apply a mapping only when an OS dictionary does not reject it.
- Treat Chinese as script and spacing conversion. Do not claim word-level
  Chinese spellcheck.
- Keep LanguageTool deferred. Harper and native OpenCC stay optional until
  standalone builds pass on all release targets.

## Consequences

- `filter`, `connection` and `categorical` keep their spellings. The old `en-GB`
  ignore entries are gone.
- A system without OS dictionaries still converts common variants.
- Release binaries must include spylls and codespell package data.
