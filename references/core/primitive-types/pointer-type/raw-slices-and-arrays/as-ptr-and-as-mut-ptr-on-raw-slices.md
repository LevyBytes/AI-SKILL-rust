# `*const [T]` and `*mut [T]`: `as_ptr` and `as_mut_ptr`

## `as_ptr`

```rust
pub const fn as_ptr(self) -> *const T
```

`impl<T> *const [T]`. Nightly-only: `slice_ptr_get`.

Returns a raw pointer to the slice's buffer.

This is equivalent to casting `self` to `*const T`, but more type-safe.

### Examples

```rust
#![feature(slice_ptr_get)]
use std::ptr;

let slice: *const [i8] = ptr::slice_from_raw_parts(ptr::null(), 3);
assert_eq!(slice.as_ptr(), ptr::null());
```

## `as_mut_ptr`

```rust
pub const fn as_mut_ptr(self) -> *mut T
```

`impl<T> *mut [T]`. Nightly-only: `slice_ptr_get`.

Returns a raw pointer to the slice's buffer.

This is equivalent to casting `self` to `*mut T`, but more type-safe.

### Examples

```rust
#![feature(slice_ptr_get)]
use std::ptr;

let slice: *mut [i8] = ptr::slice_from_raw_parts_mut(ptr::null_mut(), 3);
assert_eq!(slice.as_mut_ptr(), ptr::null_mut());
```

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L1479), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
