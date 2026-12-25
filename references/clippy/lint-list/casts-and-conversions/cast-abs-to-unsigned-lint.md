# `clippy::cast_abs_to_unsigned` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.62.0.

Message: casting the result of `abs()` to an unsigned integer can panic

## What it does

Checks for usage of the `abs()` method that cast the result to unsigned.

## Why is this bad?

The `unsigned_abs()` method avoids panic when called on the MIN value.

## Example

```rust,no_run
let x: i32 = -42;
let y: u32 = x.abs() as u32;
```

Use instead:

```rust,no_run
let x: i32 = -42;
let y: u32 = x.unsigned_abs();
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L150).
