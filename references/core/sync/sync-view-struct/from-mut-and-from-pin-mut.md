# `SyncView`: wrapping a mutable reference with `from_mut` and `from_pin_mut`

## `from_mut`

```rust
#[must_use]
pub const fn from_mut(r: &mut T) -> &mut SyncView<T>
```

`impl<T: ?Sized> SyncView<T>`. Nightly-only: `exclusive_wrapper`; const is nightly-only: `exclusive_wrapper`.

Build a _mutable_ reference to an `SyncView<T>` from
a _mutable_ reference to a `T`. This allows you to skip
building an `SyncView` with [`SyncView::new`](new-and-into-inner.md#new).

## `from_pin_mut`

```rust
#[must_use]
pub const fn from_pin_mut(r: Pin<&mut T>) -> Pin<&mut SyncView<T>>
```

`impl<T: ?Sized> SyncView<T>`. Nightly-only: `exclusive_wrapper`; const is nightly-only: `exclusive_wrapper`.

Build a _pinned mutable_ reference to an `SyncView<T>` from
a _pinned mutable_ reference to a `T`. This allows you to skip
building an `SyncView` with [`SyncView::new`](new-and-into-inner.md#new).

Source: [`sync_view.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/sync_view.rs#L174).
