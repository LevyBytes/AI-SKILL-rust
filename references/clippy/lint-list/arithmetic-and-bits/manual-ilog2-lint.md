# `clippy::manual_ilog2` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.94.0.

Message: manually reimplementing `ilog2`

## What it does

Checks for expressions like `N - x.leading_zeros()` (where `N` is one less than bit width
of `x`) or `x.ilog(2)`, which are manual reimplementations of `x.ilog2()`

## Why is this bad?

Manual reimplementations of `ilog2` increase code complexity for little benefit.

## Example

```rust,no_run
let x: u32 = 5;
let log = 31 - x.leading_zeros();
let log = x.ilog(2);
```

Use instead:

```rust,no_run
let x: u32 = 5;
let log = x.ilog2();
let log = x.ilog2();
```

Source: [`manual_ilog2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_ilog2.rs#L13).
