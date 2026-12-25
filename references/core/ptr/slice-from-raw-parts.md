# `std::ptr`: `slice_from_raw_parts` and `slice_from_raw_parts_mut`

## `slice_from_raw_parts`

```rust
pub const fn slice_from_raw_parts<T>(data: *const T, len: usize) -> *const [T]
```

`std::ptr::slice_from_raw_parts`, also `core::ptr::slice_from_raw_parts`. Stable since 1.42.0; const since 1.64.0.

Forms a raw slice from a pointer and a length.

The `len` argument is the number of **elements**, not the number of bytes.

This function is safe, but actually using the return value is unsafe.
See the documentation of [`slice::from_raw_parts`](../slice/from-raw-parts-and-from-raw-parts-mut-functions.md) for slice safety requirements.

### Examples

```rust
use std::ptr;

// create a slice pointer when starting out with a pointer to the first element
let x = [5, 6, 7];
let raw_pointer = x.as_ptr();
let slice = ptr::slice_from_raw_parts(raw_pointer, 3);
assert_eq!(unsafe { &*slice }[2], 7);
```

You must ensure that the pointer is valid and not null before dereferencing
the raw slice. A slice reference must never have a null pointer, even if it's empty.

```rust,should_panic
use std::ptr;
let danger: *const [u8] = ptr::slice_from_raw_parts(ptr::null(), 0);
unsafe {
    danger.as_ref().expect("references must not be null");
}
```

## `slice_from_raw_parts_mut`

```rust
pub const fn slice_from_raw_parts_mut<T>(data: *mut T, len: usize) -> *mut [T]
```

`std::ptr::slice_from_raw_parts_mut`, also `core::ptr::slice_from_raw_parts_mut`. Stable since 1.42.0; const since 1.83.0.

Forms a raw mutable slice from a pointer and a length.

The `len` argument is the number of **elements**, not the number of bytes.

Performs the same functionality as [`slice_from_raw_parts`](#slice_from_raw_parts), except that a
raw mutable slice is returned, as opposed to a raw immutable slice.

This function is safe, but actually using the return value is unsafe.
See the documentation of [`slice::from_raw_parts_mut`](../slice/from-raw-parts-and-from-raw-parts-mut-functions.md#from_raw_parts_mut) for slice safety requirements.

### Examples

```rust
use std::ptr;

let x = &mut [5, 6, 7];
let raw_pointer = x.as_mut_ptr();
let slice = ptr::slice_from_raw_parts_mut(raw_pointer, 3);

unsafe {
    (*slice)[2] = 99; // assign a value at an index in the slice
};

assert_eq!(unsafe { &*slice }[2], 99);
```

You must ensure that the pointer is valid and not null before dereferencing
the raw slice. A slice reference must never have a null pointer, even if it's empty.

```rust,should_panic
use std::ptr;
let danger: *mut [u8] = ptr::slice_from_raw_parts_mut(ptr::null_mut(), 0);
unsafe {
    danger.as_mut().expect("references must not be null");
}
```

Source: [`ptr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mod.rs#L1214).
