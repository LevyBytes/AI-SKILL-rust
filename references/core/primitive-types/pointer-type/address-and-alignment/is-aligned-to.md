# `pointer`: `is_aligned_to` on `*const T` and `*mut T`

## `is_aligned_to` for `*const T`

```rust
#[must_use]
pub fn is_aligned_to(self, align: usize) -> bool
```

`impl<T: PointeeSized> *const T`. Nightly-only: `pointer_is_aligned_to`.

Returns whether the pointer is aligned to `align`.

For non-`Sized` pointees this operation considers only the data pointer,
ignoring the metadata.

### Panics

The function panics if `align` is not a power-of-two (this includes 0).

### Examples

```rust
#![feature(pointer_is_aligned_to)]

// On some platforms, the alignment of i32 is less than 4.
#[repr(align(4))]
struct AlignedI32(i32);

let data = AlignedI32(42);
let ptr = &data as *const AlignedI32;

assert!(ptr.is_aligned_to(1));
assert!(ptr.is_aligned_to(2));
assert!(ptr.is_aligned_to(4));

assert!(ptr.wrapping_byte_add(2).is_aligned_to(2));
assert!(!ptr.wrapping_byte_add(2).is_aligned_to(4));

assert_ne!(ptr.is_aligned_to(8), ptr.wrapping_add(1).is_aligned_to(8));
```

## `is_aligned_to` for `*mut T`

```rust
#[must_use]
pub fn is_aligned_to(self, align: usize) -> bool
```

`impl<T: PointeeSized> *mut T`. Nightly-only: `pointer_is_aligned_to`.

Returns whether the pointer is aligned to `align`.

For non-`Sized` pointees this operation considers only the data pointer,
ignoring the metadata.

### Panics

The function panics if `align` is not a power-of-two (this includes 0).

### Examples

```rust
#![feature(pointer_is_aligned_to)]

// On some platforms, the alignment of i32 is less than 4.
#[repr(align(4))]
struct AlignedI32(i32);

let mut data = AlignedI32(42);
let ptr = &mut data as *mut AlignedI32;

assert!(ptr.is_aligned_to(1));
assert!(ptr.is_aligned_to(2));
assert!(ptr.is_aligned_to(4));

assert!(ptr.wrapping_byte_add(2).is_aligned_to(2));
assert!(!ptr.wrapping_byte_add(2).is_aligned_to(4));

assert_ne!(ptr.is_aligned_to(8), ptr.wrapping_add(1).is_aligned_to(8));
```

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L1356), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
