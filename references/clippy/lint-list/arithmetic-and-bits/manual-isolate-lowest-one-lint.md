# `clippy::manual_isolate_lowest_one` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.98.0.

Message: manual implementation of `isolate_lowest_one`

## What it does

Checks for manual implementations of isolating the lowest set bit.

## Why is this bad?

The manual bit-twiddling forms are harder to read than the standard library method.
Using `-x` can also overflow for signed minimum values.

## Example

```rust,no_run
let x: u32 = 5;
let lsb = x & x.wrapping_neg();
```

Use instead:

```rust,no_run
let x: u32 = 5;
let lsb = x.isolate_lowest_one();
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L725).
