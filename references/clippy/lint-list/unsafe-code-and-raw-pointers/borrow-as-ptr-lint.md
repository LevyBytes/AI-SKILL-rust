# `clippy::borrow_as_ptr` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.60.0.

Message: borrowing just to cast to a raw pointer

## What it does

Checks for the usage of `&expr as *const T` or
`&mut expr as *mut T`, and suggest using `&raw const` or
`&raw mut` instead.

## Why is this bad?

This would improve readability and avoid creating a reference
that points to an uninitialized value or unaligned place.
Read the `&raw` explanation in the Reference for more information.

## Example

```rust,no_run
let val = 1;
let p = &val as *const i32;

let mut val_mut = 1;
let p_mut = &mut val_mut as *mut i32;
```

Use instead:

```rust,no_run
let val = 1;
let p = &raw const val;

let mut val_mut = 1;
let p_mut = &raw mut val_mut;
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L117).
