# `NonNull`: `cast_slice` and `slice_from_raw_parts`

## `cast_slice`

```rust
#[must_use]
pub const fn cast_slice(self, len: usize) -> NonNull<[T]>
```

`impl<T> NonNull<T>`. Nightly-only: `ptr_cast_slice`.

Creates a non-null raw slice from a thin pointer and a length.

The `len` argument is the number of **elements**, not the number of bytes.

This function is safe, but dereferencing the return value is unsafe.
See the documentation of [`slice::from_raw_parts`](../../slice/from-raw-parts-and-from-raw-parts-mut-functions.md) for slice safety requirements.

### Examples

```rust
#![feature(ptr_cast_slice)]
use std::ptr::NonNull;

// create a slice pointer when starting out with a pointer to the first element
let mut x = [5, 6, 7];
let nonnull_pointer = NonNull::new(x.as_mut_ptr()).unwrap();
let slice = nonnull_pointer.cast_slice(3);
assert_eq!(unsafe { slice.as_ref()[2] }, 7);
```

(Note that this example artificially demonstrates a use of this method,
but `let slice = NonNull::from(&x[..]);` would be a better way to write code like this.)

## `slice_from_raw_parts`

```rust
#[must_use]
pub const fn slice_from_raw_parts(data: NonNull<T>, len: usize) -> Self
```

`impl<T> NonNull<[T]>`. Stable since 1.70.0; const since 1.83.0.

Creates a non-null raw slice from a thin pointer and a length.

The `len` argument is the number of **elements**, not the number of bytes.

This function is safe, but dereferencing the return value is unsafe.
See the documentation of [`slice::from_raw_parts`](../../slice/from-raw-parts-and-from-raw-parts-mut-functions.md) for slice safety requirements.

### Examples

```rust
use std::ptr::NonNull;

// create a slice pointer when starting out with a pointer to the first element
let mut x = [5, 6, 7];
let nonnull_pointer = NonNull::new(x.as_mut_ptr()).unwrap();
let slice = NonNull::slice_from_raw_parts(nonnull_pointer, 3);
assert_eq!(unsafe { slice.as_ref()[2] }, 7);
```

(Note that this example artificially demonstrates a use of this method,
but `let slice = NonNull::from(&x[..]);` would be a better way to write code like this.)

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L1350).
