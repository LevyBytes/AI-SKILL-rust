# `pointer`: `cast_mut` and `cast_const`

## `cast_mut`

```rust
pub const fn cast_mut(self) -> *mut T
```

`impl<T: PointeeSized> *const T`. Stable since 1.65.0; const since 1.65.0.

Changes constness without changing the type.

This is a bit safer than `as` because it wouldn't silently change the type if the code is
refactored.

## `cast_const`

```rust
pub const fn cast_const(self) -> *const T
```

`impl<T: PointeeSized> *mut T`. Stable since 1.65.0; const since 1.65.0.

Changes constness without changing the type.

This is a bit safer than `as` because it wouldn't silently change the type if the code is
refactored.

While not strictly required (`*mut T` coerces to `*const T`), this is provided for symmetry
with [`cast_mut`](#cast_mut) on `*const T` and may have documentation value if used instead of implicit
coercion.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L145), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
