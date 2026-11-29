# pdf-fmt work plan

Version 1.1.0 is released. This file holds the remaining work only. Choices
already made are recorded in [docs/decisions](./docs/decisions/index.md).
Release notes live in [docs/changelogs](./docs/changelogs/index.md). Use minor
version bumps sparingly.

## Current state

- Python 3.10 to 3.14, with three compiled release targets.
- BCP 47 locales: `en-US`, `en-GB`, `zh-CN`, `zh-HK`, `zh-TW` and `off`.
- Pure-Python spelling with OS dictionaries first, then codespell and spylls data.
- One CLI implementation, modular packages, PDF and CLI end-to-end tests.
- Adacovex 10% LOC gate, generated SBOM and a docs em dash gate.

## 1.1.0 (released)

- [x] Replace breame with codespell pairs and spylls OS dictionary lookup.
- [x] Show no-op defaults in `pdf-fmt.yaml` and drop the stale en-GB ignore list.
- [x] Add end-to-end coverage for the config options.

## 1.2.0: configuration and correctness

- [ ] Add defensive checks to the config schema. YAML syntax is checked today.
- [ ] Confirm and document `cores`, `ignore_locale_strings` and `enforce_locale`.
- [ ] Report time spent in multiprocessing and add a `quiet: true` option.
- [ ] Accept `us_to_uk_mapping` and `uk_to_us_mapping` that override curated pairs.
- [ ] Fix `max_chars_per_line`. Move extra characters to the next line instead of
  discarding them.
- [ ] Make `min_chars_per_line` and `max_chars_per_line` avoid splitting words.
- [ ] Fix unknown terms getting lowercased.
- [ ] Document default options in a docs directory. Give each value a no-op value.

## 1.3.0: extraction and formatting

- [ ] Improve table output.
- [ ] Continue the Unicode to non-Unicode mappings.
- [ ] Enforce a line separator after Markdown blockquotes. Let users set the
  number of line breaks before each separator.
- [ ] Allow a Markdown heading after each separator and on the first line.
- [ ] Group content under the same heading. Do not add a separator when the first
  line of two pages matches. Keep the current behaviour for other chunks.
- [ ] Stop a line separator appearing after the last line.
- [ ] Add a file metadata option for ctime, filename and file size. Keep it simple.
- [ ] Extract and embed. Test the behaviour and add defensive checks.
- [ ] Optionally keep the temporary converted PDF after conversion.
- [ ] Always join lines that hold links or HTML tags.

## 1.4.0: text quality

- [ ] Restore smart capitalisation during line joining. Make line and paragraph
  handling less opinionated.
- [ ] Join ordered and unordered list items to avoid excess line breaks.
- [ ] Add a global replace regex that runs before the rest of text processing.
- [ ] Add a regex that prefixes or suffixes a line matching a pattern.
- [ ] Enforce title case in headings.
- [ ] Add more linting rules for text quality.
- [ ] Remove the hyphen from target word prefixes and make it configurable.
- [ ] Replace a space before a single `s` with an apostrophe. Allow other symbols
  such as `:`.
- [ ] Enforce spacing on both sides of target regex strings. Enable this by
  default for brackets.
- [ ] Add a configurable prefix for each line, such as two or four spaces.
- [ ] Add minimum and maximum characters per slide, paragraph and line. Add
  minimum and maximum lines per slide.

## 1.5.0: scaling and document boundaries

- [ ] Process multiple documents with dynamic output file names.
- [ ] Add an interactive config review before overwriting values.
- [ ] Ask for the output path, allow a default directory and add tab completion.
- [ ] Detect footers with structural heuristics, not only user regexes.
- [ ] Replace unrecognised images with placeholders, or exclude images that
  dominate a text-only page.
- [ ] Skip image extraction when the path is invalid or the schema value is
  false. Add a test.
- [ ] Set the line break count before and after page separators.
- [ ] Keep ordered list numbering across page breaks until a double line break.
- [ ] Treat `[a][b]` as one enclosure block.
- [ ] Drop lines or sections below a given character count.
- [ ] Remove a whole paragraph when it starts with a given regex.

## 1.6.0: validation, code and optional backends

- [ ] Validate the structure of user config files.
- [ ] Enforce citation formats such as APA and MLA. Integrate with Zotero when
  its binary is present.
- [ ] Detect Python code blocks with AST or text parsing and enclose them with
  correct formatting and auto-indentation.
- [ ] Enclose a line starting with `#` in a code block.
- [ ] Test compiler flags locally. Include modules explicitly where needed.
- [ ] Pin and smoke-test harper-py and native OpenCC on the three release
  targets. Keep wheels unpinned until standalone builds pass.
- [ ] Keep LanguageTool deferred until all other items are in. Support a local
  server or a user-supplied API, never a silent runtime download.
