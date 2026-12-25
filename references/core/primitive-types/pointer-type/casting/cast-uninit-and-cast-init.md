# `pointer`: `cast_uninit` and `cast_init`

## `cast_uninit` for `*const T`

```rust
#[must_use]
pub const fn cast_uninit(self) -> *const MaybeUninit<T>
```

`impl<T> *const T`. Nightly-only: `cast_maybe_uninit`.

Casts from a type to its maybe-uninitialized version.

## `cast_init`

```rust
#[must_use]
pub const fn cast_init(self) -> *const T
```

`impl<T> *const MaybeUninit<T>`. Nightly-only: `cast_maybe_uninit`.

Casts from a maybe-uninitialized type to its initialized version.

This is always safe, since UB can only occur if the pointer is read
before being initialized.

## `cast_uninit` for `*mut T`

```rust
#[must_use]
pub const fn cast_uninit(self) -> *mut MaybeUninit<T>
```

`impl<T> *mut T`. Nightly-only: `cast_maybe_uninit`.

Casts from a type to its maybe-uninitialized version.

This is always safe, since UB can only occur if the pointer is read
before being initialized.

## `cast_init` for `*mut MaybeUninit<T>`

```rust
#[must_use]
pub const fn cast_init(self) -> *mut T
```

`impl<T> *mut MaybeUninit<T>`. Nightly-only: `cast_maybe_uninit`.

Casts from a maybe-uninitialized type to its initialized version.

This is always safe, since UB can only occur if the pointer is read
before being initialized.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L1370), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
