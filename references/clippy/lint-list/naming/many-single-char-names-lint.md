# `clippy::many_single_char_names` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: too many single character bindings

## What it does

Checks for too many variables whose name consists of a
single character.

## Why is this bad?

It's hard to memorize what a variable means without a
descriptive name.

## Example

```rust,ignore
let (a, b, c, d, e, f, g) = (...);
```

## Configuration

- [`single-char-binding-names-threshold`](../../configuration/lint-configuration/naming/short-forbidden-and-non-latin-names.md#single-char-binding-names-threshold): The maximum number of single char bindings a scope may have (default: `4`)

Source: [`non_expressive_names.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/non_expressive_names.rs#L33).
