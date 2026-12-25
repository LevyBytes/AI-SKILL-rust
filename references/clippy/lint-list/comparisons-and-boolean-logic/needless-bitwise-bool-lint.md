# `clippy::needless_bitwise_bool` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.54.0.

Message: Boolean expressions that use bitwise rather than lazy operators

## What it does

Checks for usage of bitwise and/or operators between booleans, where performance may be improved by using
a lazy and.

## Why is this bad?

The bitwise operators do not support short-circuiting, so it may hinder code performance.
Additionally, boolean logic "masked" as bitwise logic is not caught by lints like `unnecessary_fold`

## Known problems

This lint evaluates only when the right side is determined to have no side effects. At this time, that
determination is quite conservative.

## Example

```rust,no_run
let (x,y) = (true, false);
if x & !y {} // where both x and y are booleans
```

Use instead:

```rust,no_run
let (x,y) = (true, false);
if x && !y {}
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L855).
