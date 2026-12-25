# `std::cell::SyncUnsafeCell` struct

`std::cell::SyncUnsafeCell`, also `core::cell::SyncUnsafeCell`.

```rust
#[repr(transparent)]
pub struct SyncUnsafeCell<T: ?Sized> { /* private fields */ }
```

Nightly-only: `sync_unsafe_cell`.

[`UnsafeCell`](../unsafe-cell-struct/unsafe-cell-struct.md), but [`Sync`](../../marker/sync-trait.md).

This is just an `UnsafeCell`, except it implements `Sync`
if `T` implements `Sync`.

`UnsafeCell` doesn't implement `Sync`, to prevent accidental mis-use.
You can use `SyncUnsafeCell` instead of `UnsafeCell` to allow it to be
shared between threads, if that's intentional.
Providing proper synchronization is still the task of the user,
making this type just as unsafe to use.

See [`UnsafeCell`](../unsafe-cell-struct/unsafe-cell-struct.md) for details.

## Trait implementations

```rust
impl<T: ?Sized + Sync> Sync for SyncUnsafeCell<T>
impl<T: Default> Default for SyncUnsafeCell<T>
impl<T> From<T> for SyncUnsafeCell<T>
impl<T: CoerceUnsized<U>, U> CoerceUnsized<SyncUnsafeCell<U>> for SyncUnsafeCell<T>
impl<T: DispatchFromDyn<U>, U> DispatchFromDyn<SyncUnsafeCell<U>> for SyncUnsafeCell<T>
impl<T: ?Sized> Debug for SyncUnsafeCell<T>
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L2606).
