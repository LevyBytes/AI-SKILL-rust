# `clippy::dbg_macro` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.34.0.

Message: `dbg!` macro is intended as a debugging tool

## What it does

Checks for usage of the [`dbg!`](../../../std/macros/dbg-macro.md) macro.

## Why restrict this?

The `dbg!` macro is intended as a debugging tool. It should not be present in released
software or committed to a version control system.

## Example

```rust,ignore
dbg!(true)
```

Use instead:

```rust,ignore
true
```

## Configuration

- [`allow-dbg-in-tests`](../../configuration/lint-configuration/exemptions-in-tests-and-constants/debug-print-panic-vec-and-msrv-in-tests.md#allow-dbg-in-tests): Whether `dbg!` should be allowed in test functions or `#[cfg(test)]` (default: `false`)

Source: [`dbg_macro.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/dbg_macro.rs#L12).
