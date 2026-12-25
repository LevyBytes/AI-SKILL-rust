# `clippy::redundant_comparisons` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.73.0.

Message: double comparisons where one of them can be removed

## What it does

Checks for ineffective double comparisons against constants.

## Why is this bad?

Only one of the comparisons has any effect on the result, the programmer
probably intended to flip one of the comparison operators, or compare a
different value entirely.

## Example

```rust,no_run
# let status_code = 200;
if status_code <= 400 && status_code < 500 {}
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L908).
