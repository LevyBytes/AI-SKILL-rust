# `NonNull`: `cast_uninit` and `cast_init`

## `cast_uninit`

```rust
#[must_use]
pub const fn cast_uninit(self) -> NonNull<MaybeUninit<T>>
```

`impl<T> NonNull<T>`. Nightly-only: `cast_maybe_uninit`.

Casts from a type to its maybe-uninitialized version.

## `cast_init`

```rust
#[must_use]
pub const fn cast_init(self) -> NonNull<T>
```

`impl<T> NonNull<MaybeUninit<T>>`. Nightly-only: `cast_maybe_uninit`.

Casts from a maybe-uninitialized type to its initialized version.

This is always safe, since UB can only occur if the pointer is read
before being initialized.

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L1321).
