# `clippy::decimal_literal_representation` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: using decimal representation when hexadecimal would be better

## What it does

Warns if there is a better representation for a numeric literal.

## Why restrict this?

Especially for big powers of 2, a hexadecimal representation is usually more
readable than a decimal representation.

## Example

```text
`255` => `0xFF`
`65_535` => `0xFFFF`
`4_042_322_160` => `0xF0F0_F0F0`
```

## Configuration

- [`literal-representation-threshold`](../../configuration/lint-configuration/code-style/numeric-literal-and-bit-mask-options.md#literal-representation-threshold): The lower bound for linting decimal literals (default: `16384`)

Source: [`literal_representation.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/literal_representation.rs#L12).
