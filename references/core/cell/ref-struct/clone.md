# `Ref`: `clone`

```rust
#[must_use]
pub fn clone(orig: &Ref<'b, T>) -> Ref<'b, T>
```

`impl<'b, T: ?Sized> Ref<'b, T>`. Stable since 1.15.0; const is nightly-only: `const_ref_cell`.

Copies a `Ref`.

The `RefCell` is already immutably borrowed, so this cannot fail.

This is an associated function that needs to be used as
`Ref::clone(...)`. A `Clone` implementation or a method would interfere
with the widespread use of `r.borrow().clone()` to clone the contents of
a `RefCell`.

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L1653).
