# `clippy::manual_try_fold` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.72.0.

Message: checks for usage of `Iterator::fold` with a type that implements `Try`

## What it does

Checks for usage of `Iterator::fold` with a type that implements `Try`.

## Why is this bad?

The code should use `try_fold` instead, which short-circuits on failure, thus opening the
door for additional optimizations not possible with `fold` as rustc can guarantee the
function is never called on `None`, `Err`, etc., alleviating otherwise necessary checks. It's
also slightly more idiomatic.

## Known issues

This lint doesn't take into account whether a function does something on the failure case,
i.e., whether short-circuiting will affect behavior. Refactoring to `try_fold` is not
desirable in those cases.

## Example

```rust,no_run
vec![1, 2, 3].iter().fold(Some(0i32), |sum, i| sum?.checked_add(*i));
```

Use instead:

```rust,no_run
vec![1, 2, 3].iter().try_fold(0i32, |sum, i| sum.checked_add(*i));
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2156).
