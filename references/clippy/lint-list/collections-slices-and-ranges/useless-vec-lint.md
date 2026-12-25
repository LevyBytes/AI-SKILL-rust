# `clippy::useless_vec` (perf)

Group: `clippy::perf`. Default level: warn. Added in: pre 1.29.0.

Message: useless `vec!`

## What it does

Checks for usage of `vec![..]` when using `[..]` would
be possible.

## Why is this bad?

This is less efficient.

## Example

```rust,no_run
fn foo(_x: &[u8]) {}

foo(&vec![1, 2]);
```

Use instead:

```rust,no_run
# fn foo(_x: &[u8]) {}
foo(&[1, 2]);
```

## Configuration

- [`allow-useless-vec-in-tests`](../../configuration/lint-configuration/exemptions-in-tests-and-constants/debug-print-panic-vec-and-msrv-in-tests.md#allow-useless-vec-in-tests): Whether `useless_vec` should ignore test functions or `#[cfg(test)]` (default: `false`)
- [`too-large-for-stack`](../../configuration/lint-configuration/size-and-complexity-limits/stack-array-future-and-boxing-sizes.md#too-large-for-stack): The maximum size of objects (in bytes) that will be linted. Larger objects are ok on the heap (default: `200`)

Source: [`useless_vec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/useless_vec.rs#L59).
