# `clippy::ref_as_ptr` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.78.0.

Message: using `as` to cast a reference to pointer

## What it does

Checks for casts of references to pointer using `as`
and suggests `std::ptr::from_ref` and `std::ptr::from_mut` instead.

## Why is this bad?

Using `as` casts may result in silently changing mutability or type.

## Example

```rust,no_run
let a_ref = &1;
let a_ptr = a_ref as *const _;
```

Use instead:

```rust,no_run
let a_ref = &1;
let a_ptr = std::ptr::from_ref(a_ref);
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L765).
