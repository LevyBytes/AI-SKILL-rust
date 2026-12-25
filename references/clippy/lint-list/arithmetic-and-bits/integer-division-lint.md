# `clippy::integer_division` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.37.0.

Message: integer division may cause loss of precision

## What it does

Checks for division of integers

## Why restrict this?

When outside of some very specific algorithms,
integer division is very often a mistake because it discards the
remainder.

## Example

```rust,no_run
let x = 3 / 2;
println!("{}", x);
```

Use instead:

```rust,no_run
let x = 3f32 / 2f32;
println!("{}", x);
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L598).
