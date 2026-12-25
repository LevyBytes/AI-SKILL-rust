# `clippy::use_debug` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: use of `Debug`-based formatting

## What it does

Checks for usage of `Debug` formatting. The purpose of this
lint is to catch debugging remnants.

## Why restrict this?

The purpose of the `Debug` trait is to facilitate debugging Rust code,
and [no guarantees are made about its output](../../../core/fmt/debug-trait/debug-trait.md#stability).
It should not be used in user-facing output.

## Example

```rust,no_run
# let foo = "bar";
println!("{:?}", foo);
```

Source: [`write/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/write/mod.rs#L128).
