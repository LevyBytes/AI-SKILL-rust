# `NonZero`: creating and reading a value with `new`, `new_unchecked` and `get`

## `new`

```rust
#[must_use]
pub const fn new(n: T) -> Option<Self>
```

`impl<T> NonZero<T> where T: ZeroablePrimitive`. Stable since 1.28.0; const since 1.47.0.

Creates a non-zero if the given value is not zero.

## `new_unchecked`

```rust
#[must_use]
pub const unsafe fn new_unchecked(n: T) -> Self
```

`impl<T> NonZero<T> where T: ZeroablePrimitive`. Stable since 1.28.0; const since 1.28.0.

Creates a non-zero without checking whether the value is non-zero.
This results in undefined behavior if the value is zero.

### Safety

The value must not be zero.

## `get`

```rust
pub const fn get(self) -> T
```

`impl<T> NonZero<T> where T: ZeroablePrimitive`. Stable since 1.28.0; const since 1.34.0.

Returns the contained value as a primitive type.

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L388).
