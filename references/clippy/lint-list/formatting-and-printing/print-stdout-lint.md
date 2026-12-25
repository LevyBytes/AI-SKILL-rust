# `clippy::print_stdout` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: printing on stdout

## What it does

Checks for printing on *stdout*. The purpose of this lint
is to catch debugging remnants.

## Why restrict this?

People often print on *stdout* while debugging an
application and might forget to remove those prints afterward.

## Known problems

Only catches `print!` and `println!` calls.

## Example

```rust,no_run
println!("Hello world!");
```

## Configuration

- [`allow-print-in-tests`](../../configuration/lint-configuration/exemptions-in-tests-and-constants/debug-print-panic-vec-and-msrv-in-tests.md#allow-print-in-tests): Whether print macros (ex. `println!`) should be allowed in test functions or `#[cfg(test)]` (default: `false`)

Source: [`write/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/write/mod.rs#L58).
