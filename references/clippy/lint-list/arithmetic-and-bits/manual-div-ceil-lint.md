# `clippy::manual_div_ceil` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.83.0.

Message: manually reimplementing `div_ceil`

## What it does

Checks for an expression like `(x + (y - 1)) / y` which is a common manual reimplementation
of `x.div_ceil(y)`.

## Why is this bad?

It's simpler, clearer and more readable.

## Example

```rust,no_run
let x: i32 = 7;
let y: i32 = 4;
let div = (x + (y - 1)) / y;
```

Use instead:

```rust,no_run
#![feature(int_roundings)]
let x: i32 = 7;
let y: i32 = 4;
let div = x.div_ceil(y);
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L669).
