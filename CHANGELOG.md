# Changelog

## Unreleased

- Compare declared and observed unit labels after trimming both values, without
  mutating the schema or its digest; reject empty and whitespace-only labels.
- Normalize expected period labels after trimming, reject labels that become
  duplicates or conflict with missing tokens, and preserve the declared order
  in gap reports.
- Parse fractional and exponent-form JSON bounds as exact decimals. Preserve
  JSON number/string types in the canonical schema digest; hashes can differ
  from earlier versions that rounded or reformatted those numbers as floats.
- Treat blank entity and period keys as missing even when custom missing tokens
  omit the empty string; exclude those rows from observed keys and variation.
- Reject malformed CSV quoting detected by strict parsing instead of silently
  changing numeric or key cells. Report contextual invalid-input errors and
  preserve existing report files on CLI failure. Valid quoted/multiline input
  and row-width diagnostics are unchanged.

## 0.2.0 — 2026-10-07

Add an optional expected-entity registry to detect entities wholly absent from
the CSV and entities outside a known population. Missing entities remain
warnings; strict mode fails on them. Preserve observed entity counts and
existing schemas without a registry. Add seven regression tests for registry
validation, absent/unknown entities, CLI exit codes, and reproducibility.

## 0.1.0 — 2026-09-30

Initial implementation with a Python API, command-line interface,
synthetic examples, regression tests, and a GitHub Actions test workflow.
This is an early release; community adoption has not been measured.
