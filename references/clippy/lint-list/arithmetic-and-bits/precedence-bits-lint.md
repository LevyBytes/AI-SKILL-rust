# `clippy::precedence_bits` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.86.0.

Message: operations mixing bit shifting with bit combining/masking

## What it does

Checks for bit shifting operations combined with bit masking/combining operators
and suggest using parentheses.

## Why restrict this?

Not everyone knows the precedence of those operators by
heart, so expressions like these may trip others trying to reason about the
code.

## Example

`0x2345 & 0xF000 >> 12` equals 5, while `(0x2345 & 0xF000) >> 12` equals 2

Source: [`precedence.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/precedence.rs#L28).
