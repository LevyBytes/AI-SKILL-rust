# `std::cell::CovariantUnsafeCell` struct

`std::cell::CovariantUnsafeCell`, also `core::cell::CovariantUnsafeCell`.

```rust
#[repr(transparent)]
pub struct CovariantUnsafeCell<T: ?Sized>(/* private fields */);
```

Nightly-only: `covariant_unsafe_cell`.

**Co**variant version of [`UnsafeCell`](../unsafe-cell-struct/unsafe-cell-struct.md).

## Trait implementations

```rust
impl<T: ?Sized> !Sync for CovariantUnsafeCell<T>
impl<T: CoerceUnsized<U>, U> CoerceUnsized<CovariantUnsafeCell<U>> for CovariantUnsafeCell<T>
impl<T: ?Sized> Debug for CovariantUnsafeCell<T>
```

Source: [`covariant_unsafe_cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell/covariant_unsafe_cell.rs#L20).
