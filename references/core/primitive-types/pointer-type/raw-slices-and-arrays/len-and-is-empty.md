# `*const [T]` and `*mut [T]`: `len` and `is_empty`

## `len` for `*const [T]`

```rust
pub const fn len(self) -> usize
```

`impl<T> *const [T]`. Stable since 1.79.0; const since 1.79.0.

Returns the length of a raw slice.

The returned value is the number of **elements**, not the number of bytes.

This function is safe, even when the raw slice cannot be cast to a slice
reference because the pointer is null or unaligned.

### Examples

```rust
use std::ptr;

let slice: *const [i8] = ptr::slice_from_raw_parts(ptr::null(), 3);
assert_eq!(slice.len(), 3);
```

## `len` for `*mut [T]`

```rust
pub const fn len(self) -> usize
```

`impl<T> *mut [T]`. Stable since 1.79.0; const since 1.79.0.

Returns the length of a raw slice.

The returned value is the number of **elements**, not the number of bytes.

This function is safe, even when the raw slice cannot be cast to a slice
reference because the pointer is null or unaligned.

### Examples

```rust
use std::ptr;

let slice: *mut [i8] = ptr::slice_from_raw_parts_mut(ptr::null_mut(), 3);
assert_eq!(slice.len(), 3);
```

## `is_empty` for `*const [T]`

```rust
pub const fn is_empty(self) -> bool
```

`impl<T> *const [T]`. Stable since 1.79.0; const since 1.79.0.

Returns `true` if the raw slice has a length of 0.

### Examples

```rust
use std::ptr;

let slice: *const [i8] = ptr::slice_from_raw_parts(ptr::null(), 3);
assert!(!slice.is_empty());
```

## `is_empty` for `*mut [T]`

```rust
pub const fn is_empty(self) -> bool
```

`impl<T> *mut [T]`. Stable since 1.79.0; const since 1.79.0.

Returns `true` if the raw slice has a length of 0.

### Examples

```rust
use std::ptr;

let slice: *mut [i8] = ptr::slice_from_raw_parts_mut(ptr::null_mut(), 3);
assert!(!slice.is_empty());
```

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L1443), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
