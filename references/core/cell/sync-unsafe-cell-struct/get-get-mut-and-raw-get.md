# `SyncUnsafeCell`: access with `get`, `get_mut` and `raw_get`

## `get`

```rust
pub const fn get(&self) -> *mut T
```

`impl<T: ?Sized> SyncUnsafeCell<T>`. Nightly-only: `sync_unsafe_cell`.

Gets a mutable pointer to the wrapped value.

This can be cast to a pointer of any kind.
Ensure that the access is unique (no active references, mutable or not)
when casting to `&mut T`, and ensure that there are no mutations
or mutable aliases going on when casting to `&T`

## `get_mut`

```rust
pub const fn get_mut(&mut self) -> &mut T
```

`impl<T: ?Sized> SyncUnsafeCell<T>`. Nightly-only: `sync_unsafe_cell`.

Returns a mutable reference to the underlying data.

This call borrows the `SyncUnsafeCell` mutably (at compile-time) which
guarantees that we possess the only reference.

## `raw_get`

```rust
pub const fn raw_get(this: *const Self) -> *mut T
```

`impl<T: ?Sized> SyncUnsafeCell<T>`. Nightly-only: `sync_unsafe_cell`.

Gets a mutable pointer to the wrapped value.

See [`UnsafeCell::get`](../unsafe-cell-struct/get-and-raw-get.md#get) for details.

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L2641).
