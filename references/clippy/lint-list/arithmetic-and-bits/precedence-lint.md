# `clippy::precedence` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: operations where precedence may be unclear

## What it does

Checks for operations where precedence may be unclear and suggests to add parentheses.
It catches a mixed usage of arithmetic and bit shifting/combining operators,
as well as method calls applied to closures.

## Why is this bad?

Not everyone knows the precedence of those operators by
heart, so expressions like these may trip others trying to reason about the
code.

## Example

`1 << 2 + 3` equals 32, while `(1 << 2) + 3` equals 7

Source: [`precedence.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/precedence.rs#L9).
