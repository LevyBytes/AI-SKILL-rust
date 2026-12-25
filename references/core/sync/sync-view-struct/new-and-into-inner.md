# `SyncView`: wrapping and unwrapping a value with `new` and `into_inner`

## `new`

```rust
#[must_use]
pub const fn new(t: T) -> Self
```

`impl<T: Sized> SyncView<T>`. Nightly-only: `exclusive_wrapper`; const is nightly-only: `exclusive_wrapper`.

Wrap a value in an `SyncView`

## `into_inner`

```rust
#[must_use]
pub const fn into_inner(self) -> T
```

`impl<T: Sized> SyncView<T>`. Nightly-only: `exclusive_wrapper`; const is nightly-only: `exclusive_wrapper`.

Unwrap the value contained in the `SyncView`

Source: [`sync_view.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/sync_view.rs#L136).
