# `clippy::upper_case_acronyms` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.51.0.

Message: capitalized acronyms are against the naming convention

## What it does

Checks for fully capitalized names and optionally names containing a capitalized acronym.

## Why is this bad?

In CamelCase, acronyms count as one word.
See [naming conventions](https://rust-lang.github.io/api-guidelines/naming.html#casing-conforms-to-rfc-430-c-case)
for more.

By default, the lint only triggers on fully-capitalized names.
You can use the `upper-case-acronyms-aggressive: true` config option to enable linting
on all camel case names

## Known problems

When two acronyms are contiguous, the lint can't tell where
the first acronym ends and the second starts, so it suggests to lowercase all of
the letters in the second acronym.

## Example

```rust,no_run
struct HTTPResponse;
```

Use instead:

```rust,no_run
struct HttpResponse;
```

## Configuration

- [`avoid-breaking-exported-api`](../../configuration/lint-configuration/public-api-and-item-scope-options.md#avoid-breaking-exported-api) (default: `true`)
- [`upper-case-acronyms-aggressive`](../../configuration/lint-configuration/naming/parameter-renames-and-acronym-case.md#upper-case-acronyms-aggressive): Enables verbose mode. Triggers if there is more than one uppercase char next to each other (default: `false`)

Source: [`upper_case_acronyms.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/upper_case_acronyms.rs#L9).
