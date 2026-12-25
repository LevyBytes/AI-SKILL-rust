# `clippy::mistyped_literal_suffixes` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.30.0.

Message: mistyped literal suffix

## What it does

Warns for mistyped suffix in literals

## Why is this bad?

This is most probably a typo

## Known problems

- Does not match on integers too large to fit in the corresponding unsigned type
- Does not match on `_127` since that is a valid grouping for decimal and octal numbers

## Example

```rust,ignore
`2_32` => `2_i32`
`250_8 => `250_u8`
```

Source: [`literal_representation.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/literal_representation.rs#L79).
