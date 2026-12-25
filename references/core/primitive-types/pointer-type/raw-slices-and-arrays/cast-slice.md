# `pointer`: `cast_slice` on `*const T` and `*mut T`

## `cast_slice` for `*const T`

```rust
pub const fn cast_slice(self, len: usize) -> *const [T]
```

`impl<T> *const T`. Nightly-only: `ptr_cast_slice`.

Forms a raw slice from a pointer and a length.

The `len` argument is the number of **elements**, not the number of bytes.

This function is safe, but actually using the return value is unsafe.
See the documentation of [`slice::from_raw_parts`](../../../slice/from-raw-parts-and-from-raw-parts-mut-functions.md) for slice safety requirements.

### Examples

```rust
#![feature(ptr_cast_slice)]

// create a slice pointer when starting out with a pointer to the first element
let x = [5, 6, 7];
let raw_slice = x.as_ptr().cast_slice(3);
assert_eq!(unsafe { &*raw_slice }[2], 7);
```

You must ensure that the pointer is valid and not null before dereferencing
the raw slice. A slice reference must never have a null pointer, even if it's empty.

```rust,should_panic
#![feature(ptr_cast_slice)]
use std::ptr;
let danger: *const [u8] = ptr::null::<u8>().cast_slice(0);
unsafe {
    danger.as_ref().expect("references must not be null");
}
```

## `cast_slice` for `*mut T`

```rust
pub const fn cast_slice(self, len: usize) -> *mut [T]
```

`impl<T> *mut T`. Nightly-only: `ptr_cast_slice`.

Forms a raw mutable slice from a pointer and a length.

The `len` argument is the number of **elements**, not the number of bytes.

Performs the same functionality as `cast_slice` on a `*const T`, except that a
raw mutable slice is returned, as opposed to a raw immutable slice.

This function is safe, but actually using the return value is unsafe.
See the documentation of [`slice::from_raw_parts_mut`](../../../slice/from-raw-parts-and-from-raw-parts-mut-functions.md#from_raw_parts_mut) for slice safety requirements.

### Examples

```rust
#![feature(ptr_cast_slice)]

let x = &mut [5, 6, 7];
let raw_mut_slice = x.as_mut_ptr().cast_slice(3);

unsafe {
    (*raw_mut_slice)[2] = 99; // assign a value at an index in the slice
};

assert_eq!(unsafe { &*raw_mut_slice }[2], 99);
```

You must ensure that the pointer is valid and not null before dereferencing
the raw slice. A slice reference must never have a null pointer, even if it's empty.

```rust,should_panic
#![feature(ptr_cast_slice)]
use std::ptr;
let danger: *mut [u8] = ptr::null_mut::<u8>().cast_slice(0);
unsafe {
    danger.as_mut().expect("references must not be null");
}
```

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L1407), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
