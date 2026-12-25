# `*const [T; N]` and `*mut [T; N]`: `as_ptr`, `as_mut_ptr`, `as_slice` and `as_mut_slice`

## `as_ptr` for `*const [T; N]`

```rust
pub const fn as_ptr(self) -> *const T
```

`impl<T, const N: usize> *const [T; N]`. Nightly-only: `array_ptr_get`.

Returns a raw pointer to the array's buffer.

This is equivalent to casting `self` to `*const T`, but more type-safe.

### Examples

```rust
#![feature(array_ptr_get)]
use std::ptr;

let arr: *const [i8; 3] = ptr::null();
assert_eq!(arr.as_ptr(), ptr::null());
```

## `as_slice`

```rust
pub const fn as_slice(self) -> *const [T]
```

`impl<T, const N: usize> *const [T; N]`. Nightly-only: `array_ptr_get`.

Returns a raw pointer to a slice containing the entire array.

### Examples

```rust
#![feature(array_ptr_get)]

let arr: *const [i32; 3] = &[1, 2, 4] as *const [i32; 3];
let slice: *const [i32] = arr.as_slice();
assert_eq!(slice.len(), 3);
```

## `as_mut_ptr` for `*mut [T; N]`

```rust
pub const fn as_mut_ptr(self) -> *mut T
```

`impl<T, const N: usize> *mut [T; N]`. Nightly-only: `array_ptr_get`.

Returns a raw pointer to the array's buffer.

This is equivalent to casting `self` to `*mut T`, but more type-safe.

### Examples

```rust
#![feature(array_ptr_get)]
use std::ptr;

let arr: *mut [i8; 3] = ptr::null_mut();
assert_eq!(arr.as_mut_ptr(), ptr::null_mut());
```

## `as_mut_slice`

```rust
pub const fn as_mut_slice(self) -> *mut [T]
```

`impl<T, const N: usize> *mut [T; N]`. Nightly-only: `array_ptr_get`.

Returns a raw pointer to a mutable slice containing the entire array.

### Examples

```rust
#![feature(array_ptr_get)]

let mut arr = [1, 2, 5];
let ptr: *mut [i32; 3] = &mut arr;
unsafe {
    (&mut *ptr.as_mut_slice())[..2].copy_from_slice(&[3, 4]);
}
assert_eq!(arr, [3, 4, 5]);
```

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L1568), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
