# `clippy::unimplemented` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: `unimplemented!` should not be present in production code

## What it does

Checks for usage of `unimplemented!`.

## Why restrict this?

This macro, or panics in general, may be unwanted in production code.

## Example

```rust,no_run
unimplemented!();
```

Source: [`panic_unimplemented.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/panic_unimplemented.rs#L60).
