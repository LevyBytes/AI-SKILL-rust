# `clippy::ptr_eq` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.49.0.

Message: use `std::ptr::eq` when comparing raw pointers

## What it does

Use `std::ptr::eq` when applicable

## Why is this bad?

`ptr::eq` can be used to compare `&T` references
(which coerce to `*const T` implicitly) by their address rather than
comparing the values they point to.

## Example

```rust,no_run
let a = &[1, 2, 3];
let b = &[1, 2, 3];

assert!(a as *const _ as usize == b as *const _ as usize);
```

Use instead:

```rust,no_run
let a = &[1, 2, 3];
let b = &[1, 2, 3];

assert!(std::ptr::eq(a, b));
```

Source: [`ptr/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/ptr/mod.rs#L108).
