# `pointer`: `cast_array`, `as_array` and `as_mut_array`

## `cast_array` for `*const T`

```rust
pub const fn cast_array<const N: usize>(self) -> *const [T; N]
```

`impl<T> *const T`. Nightly-only: `ptr_cast_array`.

Casts from a pointer-to-`T` to a pointer-to-`[T; N]`.

## `as_array`

```rust
#[must_use]
pub const fn as_array<const N: usize>(self) -> Option<*const [T; N]>
```

`impl<T> *const [T]`. Stable since 1.93.0; const since 1.93.0.

Gets a raw pointer to the underlying array.

If `N` is not exactly equal to the length of `self`, then this method returns `None`.

## `cast_array` for `*mut T`

```rust
pub const fn cast_array<const N: usize>(self) -> *mut [T; N]
```

`impl<T> *mut T`. Nightly-only: `ptr_cast_array`.

Casts from a pointer-to-`T` to a pointer-to-`[T; N]`.

## `as_mut_array`

```rust
#[must_use]
pub const fn as_mut_array<const N: usize>(self) -> Option<*mut [T; N]>
```

`impl<T> *mut [T]`. Stable since 1.93.0; const since 1.93.0.

Gets a raw, mutable pointer to the underlying array.

If `N` is not exactly equal to the length of `self`, then this method returns `None`.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L1547), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
