# `std::ptr`: wide pointers with `from_raw_parts`, `from_raw_parts_mut` and `metadata`

## `from_raw_parts`

```rust
pub const fn from_raw_parts<T: PointeeSized>(
    data_pointer: *const impl Thin,
    metadata: <T as Pointee>::Metadata,
) -> *const T
```

`std::ptr::from_raw_parts`, also `core::ptr::from_raw_parts`. Nightly-only: `ptr_metadata`.

Forms a (possibly-wide) raw pointer from a data pointer and metadata.

This function is safe but the returned pointer is not necessarily safe to dereference.
For slices, see the documentation of [`slice::from_raw_parts`](../slice/from-raw-parts-and-from-raw-parts-mut-functions.md) for safety requirements.
For trait objects, the metadata must come from a pointer to the same underlying erased type.

If you are attempting to deconstruct a DST in a generic context to be reconstructed later,
a thin pointer can always be obtained by casting `*const T` to `*const ()`.

## `from_raw_parts_mut`

```rust
pub const fn from_raw_parts_mut<T: PointeeSized>(
    data_pointer: *mut impl Thin,
    metadata: <T as Pointee>::Metadata,
) -> *mut T
```

`std::ptr::from_raw_parts_mut`, also `core::ptr::from_raw_parts_mut`. Nightly-only: `ptr_metadata`.

Performs the same functionality as [`from_raw_parts`](#from_raw_parts), except that a
raw `*mut` pointer is returned, as opposed to a raw `*const` pointer.

See the documentation of [`from_raw_parts`](#from_raw_parts) for more details.

## `metadata`

```rust
pub const fn metadata<T: PointeeSized>(ptr: *const T) -> <T as Pointee>::Metadata
```

`std::ptr::metadata`, also `core::ptr::metadata`. Nightly-only: `ptr_metadata`.

Extracts the metadata component of a pointer.

Values of type `*mut T`, `&T`, or `&mut T` can be passed directly to this function
as they implicitly coerce to `*const T`.

### Example

```rust
#![feature(ptr_metadata)]

assert_eq!(std::ptr::metadata("foo"), 3_usize);
```

Source: [`metadata.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/metadata.rs#L116).
