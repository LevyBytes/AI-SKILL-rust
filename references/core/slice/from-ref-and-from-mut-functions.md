# `std::slice::from_ref` and `from_mut` functions

## `from_mut`

```rust
#[must_use]
pub const fn from_mut<T>(s: &mut T) -> &mut [T]
```

`std::slice::from_mut`, also `core::slice::from_mut`. Stable since 1.28.0; const since 1.83.0.

Converts a reference to T into a slice of length 1 (without copying).

## `from_ref`

```rust
#[must_use]
pub const fn from_ref<T>(s: &T) -> &[T]
```

`std::slice::from_ref`, also `core::slice::from_ref`. Stable since 1.28.0; const since 1.63.0.

Converts a reference to T into a slice of length 1 (without copying).

Source: [`raw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/raw.rs#L211).
