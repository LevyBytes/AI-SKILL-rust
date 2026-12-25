# `SyncView`: reaching the value with `as_ref`, `as_mut`, `as_pin_ref` and `as_pin_mut`

## `as_pin_mut`

```rust
#[must_use]
pub const fn as_pin_mut(self: Pin<&mut Self>) -> Pin<&mut T>
```

`impl<T: ?Sized> SyncView<T>`. Nightly-only: `exclusive_wrapper`; const is nightly-only: `exclusive_wrapper`.

Gets pinned exclusive access to the underlying value.

`SyncView` is considered to _structurally pin_ the underlying
value, which means _unpinned_ `SyncView`s can produce _unpinned_
access to the underlying value, but _pinned_ `SyncView`s only
produce _pinned_ access to the underlying value.

## `as_pin_ref`

```rust
#[must_use]
pub const fn as_pin_ref(self: Pin<&Self>) -> Pin<&T>
```

`impl<T: ?Sized + Sync> SyncView<T>`. Nightly-only: `exclusive_wrapper`; const is nightly-only: `exclusive_wrapper`.

Gets pinned shared access to the underlying value.

`SyncView` is considered to _structurally pin_ the underlying
value, which means _unpinned_ `SyncView`s can produce _unpinned_
access to the underlying value, but _pinned_ `SyncView`s only
produce _pinned_ access to the underlying value.

## `AsRef<T>` for `SyncView<T>`

```rust
impl<T> AsRef<T> for SyncView<T> where T: Sync + ?Sized {
    fn as_ref(&self) -> &T;
}
```

Nightly-only: `exclusive_wrapper`; const is nightly-only: `const_convert`.

Gets shared access to the underlying value.

## `AsMut<T>` for `SyncView<T>`

```rust
impl<T> AsMut<T> for SyncView<T> where T: ?Sized {
    fn as_mut(&mut self) -> &mut T;
}
```

Nightly-only: `exclusive_wrapper`; const is nightly-only: `const_convert`.

Gets exclusive access to the underlying value.

Source: [`sync_view.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/sync_view.rs#L161).
