# `clippy::panic` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.40.0.

Message: usage of the `panic!` macro

## What it does

Checks for usage of `panic!`.

## Why restrict this?

This macro, or panics in general, may be unwanted in production code.

## Example

```rust,no_run
panic!("even with a good reason");
```

## Configuration

- [`allow-panic-in-tests`](../../configuration/lint-configuration/exemptions-in-tests-and-constants/debug-print-panic-vec-and-msrv-in-tests.md#allow-panic-in-tests): Whether `panic` should be allowed in test functions or `#[cfg(test)]` (default: `false`)

Source: [`panic_unimplemented.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/panic_unimplemented.rs#L21).
