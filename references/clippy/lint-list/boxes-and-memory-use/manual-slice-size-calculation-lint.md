# `clippy::manual_slice_size_calculation` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.70.0.

Message: manual slice size calculation

## What it does

When `a` is `&[T]`, detect `a.len() * size_of::<T>()` and suggest `size_of_val(a)`
instead.

## Why is this better?

* Shorter to write
* Removes the need for the human and the compiler to worry about overflow in the
  multiplication
* Potentially faster at runtime as rust emits special no-wrapping flags when it
  calculates the byte length
* Less turbofishing

## Example

```rust,no_run
# let data : &[i32] = &[1, 2, 3];
let newlen = data.len() * size_of::<i32>();
```

Use instead:

```rust,no_run
# let data : &[i32] = &[1, 2, 3];
let newlen = size_of_val(data);
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`manual_slice_size_calculation.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_slice_size_calculation.rs#L12).
