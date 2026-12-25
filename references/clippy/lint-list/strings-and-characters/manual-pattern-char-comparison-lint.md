# `clippy::manual_pattern_char_comparison` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.81.0.

Message: manual char comparison in string patterns

## What it does

Checks for manual `char` comparison in string patterns

## Why is this bad?

This can be written more concisely using a `char` or an array of `char`.
This is more readable and more optimized when comparing to only one `char`.

## Example

```rust,no_run
"Hello World!".trim_end_matches(|c| c == '.' || c == ',' || c == '!' || c == '?');
```

Use instead:

```rust,no_run
"Hello World!".trim_end_matches(['.', ',', '!', '?']);
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`string_patterns.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/string_patterns.rs#L20).
