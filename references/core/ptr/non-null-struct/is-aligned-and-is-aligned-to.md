# `NonNull`: `is_aligned` and `is_aligned_to`

## `is_aligned`

```rust
#[must_use]
pub fn is_aligned(self) -> bool
where
    T: Sized,
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.79.0.

Returns whether the pointer is properly aligned for `T`.

### Examples

```rust
use std::ptr::NonNull;

// On some platforms, the alignment of i32 is less than 4.
#[repr(align(4))]
struct AlignedI32(i32);

let data = AlignedI32(42);
let ptr = NonNull::<AlignedI32>::from(&data);

assert!(ptr.is_aligned());
assert!(!NonNull::new(ptr.as_ptr().wrapping_byte_add(1)).unwrap().is_aligned());
```

## `is_aligned_to`

```rust
#[must_use]
pub fn is_aligned_to(self, align: usize) -> bool
```

`impl<T: PointeeSized> NonNull<T>`. Nightly-only: `pointer_is_aligned_to`.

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

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L1271).
