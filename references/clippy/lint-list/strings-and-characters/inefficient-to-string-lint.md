# `clippy::inefficient_to_string` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.40.0.

Message: using `to_string` on `&&T` where `T: ToString`

## What it does

Checks for usage of `.to_string()` on an `&&T` where
`T` implements `ToString` directly (like `&&str` or `&&String`).

## Why is this bad?

In versions of the compiler before Rust 1.82.0, this bypasses the specialized
implementation of `ToString` and instead goes through the more expensive string
formatting facilities.

## Example

```rust,no_run
// Generic implementation for `T: Display` is used (slow)
["foo", "bar"].iter().map(|s| s.to_string());

// OK, the specialized impl is used
["foo", "bar"].iter().map(|&s| s.to_string());
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1085).
