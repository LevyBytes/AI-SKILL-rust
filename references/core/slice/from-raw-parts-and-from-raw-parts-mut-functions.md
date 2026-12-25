# `std::slice::from_raw_parts` and `from_raw_parts_mut` functions

## `std::slice::from_raw_parts` function

```rust
#[must_use]
pub const unsafe fn from_raw_parts<'a, T>(data: *const T, len: usize) -> &'a [T]
```

`std::slice::from_raw_parts`, also `core::slice::from_raw_parts`. Stable since 1.0.0; const since 1.64.0.

Forms a slice from a pointer and a length.

The `len` argument is the number of **elements**, not the number of bytes.

### Safety

Behavior is undefined if any of the following conditions are violated:

* `data` must be non-null, [valid](../ptr/ptr-module-validity-and-alignment.md#safety) for reads for `len * size_of::<T>()` many bytes,
  and it must be properly aligned. This means in particular:

    * The entire memory range of this slice must be contained within a single allocation!
      Slices can never span across multiple allocations. See [below](from-raw-parts-examples.md#incorrect-usage)
      for an example incorrectly not taking this into account.
    * `data` must be non-null and aligned even for zero-length slices or slices of ZSTs. One
      reason for this is that enum layout optimizations may rely on references
      (including slices of any length) being aligned and non-null to distinguish
      them from other data. You can obtain a pointer that is usable as `data`
      for zero-length slices using [`NonNull::dangling()`](../ptr/non-null-struct/dangling.md).

* `data` must point to `len` consecutive properly initialized values of type `T`.

* The memory referenced by the returned slice must not be mutated for the duration
  of lifetime `'a`, except inside an `UnsafeCell`.

* The total size `len * size_of::<T>()` of the slice must be no larger than `isize::MAX`,
  and adding that size to `data` must not "wrap around" the address space.
  See the safety documentation of [`pointer::offset`](../primitive-types/pointer-type/arithmetic/offset-and-byte-offset-on-const-pointers.md#offset).

## Caveat

[Choosing the lifetime of the returned slice](from-ptr-range-function.md#caveat).

## `from_raw_parts_mut`

```rust
#[must_use]
pub const unsafe fn from_raw_parts_mut<'a, T>(data: *mut T, len: usize) -> &'a mut [T]
```

`std::slice::from_raw_parts_mut`, also `core::slice::from_raw_parts_mut`. Stable since 1.0.0; const since 1.83.0.

Performs the same functionality as `from_raw_parts`, except that a
mutable slice is returned.

### Safety

Behavior is undefined if any of the following conditions are violated:

* `data` must be non-null, [valid](../ptr/ptr-module-validity-and-alignment.md#safety) for both reads and writes for `len * size_of::<T>()` many bytes,
  and it must be properly aligned. This means in particular:

    * The entire memory range of this slice must be contained within a single allocation!
      Slices can never span across multiple allocations.
    * `data` must be non-null and aligned even for zero-length slices or slices of ZSTs. One
      reason for this is that enum layout optimizations may rely on references
      (including slices of any length) being aligned and non-null to distinguish
      them from other data. You can obtain a pointer that is usable as `data`
      for zero-length slices using [`NonNull::dangling()`](../ptr/non-null-struct/dangling.md).

* `data` must point to `len` consecutive properly initialized values of type `T`.

* The memory referenced by the returned slice must not be accessed through any other pointer
  (not derived from the return value) for the duration of lifetime `'a`.
  Both read and write accesses are forbidden.

* The total size `len * size_of::<T>()` of the slice must be no larger than `isize::MAX`,
  and adding that size to `data` must not "wrap around" the address space.
  See the safety documentation of [`pointer::offset`](../primitive-types/pointer-type/arithmetic/offset-and-byte-offset-on-const-pointers.md#offset).

Source: [`raw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/raw.rs#L124).
