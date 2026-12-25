# `clippy::integer_division_remainder_used` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.79.0.

Message: use of disallowed default division and remainder operations

## What it does

Checks for the usage of division (`/`) and remainder (`%`) operations
when performed on any integer types using the default `Div` and `Rem` trait implementations.

## Why restrict this?

In cryptographic contexts, division can result in timing sidechannel vulnerabilities,
and needs to be replaced with constant-time code instead (e.g. Barrett reduction).

## Example

```rust,no_run
let my_div = 10 / 2;
```

Use instead:

```rust,no_run
let my_div = 10 >> 1;
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L624).
