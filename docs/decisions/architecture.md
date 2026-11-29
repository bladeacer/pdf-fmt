# Architecture

## Context

The 0.8.3 tree had three startup implementations, two empty packages and two
modules above the 10% LOC gate. Some dependencies needed native wheels.

## Decision

- Split packages by duty: core, spell, formatting, parser, processing, image,
  config and startup.
- Keep one CLI implementation in `pdf_fmt.main`. Entry-point scripts are thin
  wrappers.
- Create one spelling backend per worker, lazily.
- Prefer pure-Python dependencies. Native wheels stay optional and need
  standalone smoke tests.
- Use the sibling adacovex binary for the 10% LOC gate and the SBOM. Keep only
  `sbom.json`.
- Target Python 3.10 to 3.14 and keep the three compiled release targets.

## Consequences

- Every source file stays under the LOC gate.
- Alpine and other musl systems can run the script without native spellcheck
  wheels.
- A change to dependencies needs a fresh SBOM and Nuitka data includes.
