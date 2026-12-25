# `std::array::from_ref` and `from_mut`

## `from_ref`

```rust
pub const fn from_ref<T>(s: &T) -> &[T; 1]
```

`std::array::from_ref`, also `core::array::from_ref`. Stable since 1.53.0; const since 1.63.0.

Converts a reference to `T` into a reference to an array of length 1 (without copying).

## `from_mut`

```rust
pub const fn from_mut<T>(s: &mut T) -> &mut [T; 1]
```

`std::array::from_mut`, also `core::array::from_mut`. Stable since 1.53.0; const since 1.83.0.

Converts a mutable reference to `T` into a mutable reference to an array of length 1 (without copying).

Source: [`array`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/array/mod.rs#L166).
