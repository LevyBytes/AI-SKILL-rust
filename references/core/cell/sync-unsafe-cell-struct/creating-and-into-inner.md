# `SyncUnsafeCell`: `new`, `Default`, `From` and `into_inner`

## `new`

```rust
pub const fn new(value: T) -> Self
```

`impl<T> SyncUnsafeCell<T>`. Nightly-only: `sync_unsafe_cell`.

Constructs a new instance of `SyncUnsafeCell` which will wrap the specified value.

## `into_inner`

```rust
pub const fn into_inner(self) -> T
```

`impl<T> SyncUnsafeCell<T>`. Nightly-only: `sync_unsafe_cell`; const is nightly-only: `sync_unsafe_cell`.

Unwraps the value, consuming the cell.

## `Default` for `SyncUnsafeCell<T>`

```rust
impl<T: Default> Default for SyncUnsafeCell<T> {
    fn default() -> SyncUnsafeCell<T>;
}
```

Nightly-only: `sync_unsafe_cell`; const is nightly-only: `const_default`.

Creates an `SyncUnsafeCell`, with the `Default` value for T.

## `From<T>` for `SyncUnsafeCell<T>`

```rust
impl<T> From<T> for SyncUnsafeCell<T> {
    fn from(t: T) -> SyncUnsafeCell<T>;
}
```

Nightly-only: `sync_unsafe_cell`; const is nightly-only: `const_convert`.

Creates a new `SyncUnsafeCell<T>` containing the given value.

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L2617).
