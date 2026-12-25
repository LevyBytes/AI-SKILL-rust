# `NonNull`: `from_ref`, `from_mut` and `From` a reference

## `from_ref`

```rust
pub const fn from_ref(r: &T) -> Self
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.89.0; const since 1.89.0.

Converts a reference to a `NonNull` pointer.

## `from_mut`

```rust
pub const fn from_mut(r: &mut T) -> Self
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.89.0; const since 1.89.0.

Converts a mutable reference to a `NonNull` pointer.

## `From<&mut T>` for `NonNull<T>`

```rust
impl<T: PointeeSized> From<&mut T> for NonNull<T> {
    fn from(r: &mut T) -> Self;
}
```

Stable since 1.25.0; const is nightly-only: `const_convert`.

Converts a `&mut T` to a `NonNull<T>`.

This conversion is safe and infallible since references cannot be null.

## `From<&T>` for `NonNull<T>`

```rust
impl<T: PointeeSized> From<&T> for NonNull<T> {
    fn from(r: &T) -> Self;
}
```

Stable since 1.25.0; const is nightly-only: `const_convert`.

Converts a `&T` to a `NonNull<T>`.

This conversion is safe and infallible since references cannot be null.

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L292).
