# `clippy::unreachable` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.40.0.

Message: usage of the `unreachable!` macro

## What it does

Checks for usage of `unreachable!`.

## Why restrict this?

This macro, or panics in general, may be unwanted in production code.

## Example

```rust,no_run
unreachable!();
```

Source: [`panic_unimplemented.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/panic_unimplemented.rs#L77).
