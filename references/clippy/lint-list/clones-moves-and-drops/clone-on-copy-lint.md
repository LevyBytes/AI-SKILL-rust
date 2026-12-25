# `clippy::clone_on_copy` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: using `clone` on a `Copy` type

## What it does

Checks for usage of `.clone()` on a `Copy` type.

## Why is this bad?

The only reason `Copy` types implement `Clone` is for
generics, not for using the `clone` method on a concrete type.

## Example

```rust,no_run
42u64.clone();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L422).
