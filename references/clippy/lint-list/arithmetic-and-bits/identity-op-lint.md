# `clippy::identity_op` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: using identity operations, e.g., `x + 0` or `y / 1`

## What it does

Checks for identity operations, e.g., `x + 0`.

## Why is this bad?

This code can be removed without changing the
meaning. So it just obscures what's going on. Delete it mercilessly.

## Example

```rust,no_run
# let x = 1;
x / 1 + 0 * 1 - 0 | 0;
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L520).
