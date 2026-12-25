# `NonNull`: `as_non_null_ptr` and `as_mut_ptr` for slices

## `as_non_null_ptr`

```rust
#[must_use]
pub const fn as_non_null_ptr(self) -> NonNull<T>
```

`impl<T> NonNull<[T]>`. Nightly-only: `slice_ptr_get`.

Returns a non-null pointer to the slice's buffer.

### Examples

```rust
#![feature(slice_ptr_get)]
use std::ptr::NonNull;

let slice: NonNull<[i8]> = NonNull::slice_from_raw_parts(NonNull::dangling(), 3);
assert_eq!(slice.as_non_null_ptr(), NonNull::<i8>::dangling());
```

## `as_mut_ptr`

```rust
#[must_use]
pub const fn as_mut_ptr(self) -> *mut T
```

`impl<T> NonNull<[T]>`. Nightly-only: `slice_ptr_get`.

Returns a raw pointer to the slice's buffer.

### Examples

```rust
#![feature(slice_ptr_get)]
use std::ptr::NonNull;

let slice: NonNull<[i8]> = NonNull::slice_from_raw_parts(NonNull::dangling(), 3);
assert_eq!(slice.as_mut_ptr(), NonNull::<i8>::dangling().as_ptr());
```

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L1453).
