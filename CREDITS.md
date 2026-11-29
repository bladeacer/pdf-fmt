# Credits

bladeacer maintains `pdf-fmt`.

## SimpleEnglish skill

The technical writing rules in this repo come from the
[SimpleEnglish skill](https://github.com/AminBlg/SimpleEnglish), version 1.3.0
(ASD-STE100 Issue 9, 2025-01-15). Upstream is MIT licensed. See
[the upstream licence](https://github.com/AminBlg/SimpleEnglish/blob/main/LICENSE).

We vendor the skill at `skills/simple-english/` so contributors need no network
access to load it. The copy holds `SKILL.md` and three reference files. It is
unmodified upstream text.

We apply two project overrides. We use British spelling, and our docs gate
rejects em dashes. The gate lives in `tools/check_docs.py` and runs through
`make docs-check`.

## Spelling data

English variant pairs come from
[codespell](https://github.com/codespell-project/codespell) 2.4.3. Upstream code
is GPL-2.0-only and its dictionaries are derived from CC BY-SA 3.0 sources. We
read the pair file at runtime. We do not copy the data into this repo. See
[the upstream licence note](https://github.com/codespell-project/codespell#license).

OS Hunspell dictionaries are read by
[spylls](https://github.com/zverok/spylls) 0.1.7, a pure-Python Hunspell port
under MPL-2.0. Its bundled `en_US` dictionary is used when the OS has none. See
[the upstream licence](https://github.com/zverok/spylls/blob/master/LICENSE).

## Dependencies

`pyproject.toml` lists the runtime and build dependencies. `sbom.json` records
the dependency inventory.
