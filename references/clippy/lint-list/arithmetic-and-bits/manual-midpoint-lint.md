# `clippy::manual_midpoint` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.87.0.

Message: manual implementation of `midpoint` which can overflow

## What it does

Checks for manual implementation of `midpoint`.

## Why is this bad?

Using `(x + y) / 2` or `(x + y) >> 1` on integer types might cause an overflow on the
intermediate addition result. The latter will only warn for unsigned integer types.
Similar for floating-point `(x + y) / 2.0` and `(x + y) * 0.5`.

## Example

```rust,no_run
# let a: u32 = 0;
let c = (a + 10) / 2;
let d = (a + 10) >> 1;
let b: f32 = 0.0;
let e = (b + 10.0) / 2.0;
let f = (b + 10.0) * 0.5;
```

Use instead:

```rust,no_run
# let a: u32 = 0;
let c = u32::midpoint(a, 10);
let d = u32::midpoint(a, 10);
let b: f32 = 0.0;
let e = f32::midpoint(b, 10.0);
let f = f32::midpoint(b, 10.0);
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L749).
