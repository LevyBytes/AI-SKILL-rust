# `*const [T]` and `*mut [T]`: `as_uninit_slice`

## `as_uninit_slice` for `*const [T]`

```rust
pub const unsafe fn as_uninit_slice<'a>(self) -> Option<&'a [MaybeUninit<T>]>
```

`impl<T> *const [T]`. Nightly-only: `ptr_as_uninit`.

Returns `None` if the pointer is null, or else returns a shared slice to
the value wrapped in `Some`. In contrast to [`as_ref`](../null-and-references/as-ref-on-const-pointers.md), this does not require
that the value has to be initialized.

### Safety

When calling this method, you have to ensure that *either* the pointer is null *or*
all of the following are true:

* The pointer must be [valid](../../../ptr/ptr-module-validity-and-alignment.md#safety) for reads for `ptr.len() * size_of::<T>()` many bytes,
  and it must be properly aligned. This means in particular:

* The entire memory range of this slice must be contained within a single [allocation](../../../ptr/allocation.md#allocation)!
  Slices can never span across multiple allocations.

* The pointer must be aligned even for zero-length slices. One
  reason for this is that enum layout optimizations may rely on references
  (including slices of any length) being aligned and non-null to distinguish
  them from other data. You can obtain a pointer that is usable as `data`
  for zero-length slices using [`NonNull::dangling()`](../../../ptr/non-null-struct/dangling.md).

* The total size `ptr.len() * size_of::<T>()` of the slice must be no larger than `isize::MAX`.
  See the safety documentation of [`pointer::offset`](../arithmetic/offset-and-byte-offset-on-const-pointers.md#offset).

* You must enforce Rust's aliasing rules, since the returned lifetime `'a` is
  arbitrarily chosen and does not necessarily reflect the actual lifetime of the data.
  In particular, while this reference exists, the memory the pointer points to must
  not get mutated (except inside `UnsafeCell`).

This applies even if the result of this method is unused!

See also [`slice::from_raw_parts`](../../../slice/from-raw-parts-and-from-raw-parts-mut-functions.md).

### Panics during const evaluation

This method will panic during const evaluation if the pointer cannot be
determined to be null or not. See [`is_null`](../null-and-references/is-null.md) for more information.

## `as_uninit_slice` for `*mut [T]`

```rust
pub const unsafe fn as_uninit_slice<'a>(self) -> Option<&'a [MaybeUninit<T>]>
```

`impl<T> *mut [T]`. Nightly-only: `ptr_as_uninit`.

Returns `None` if the pointer is null, or else returns a shared slice to
the value wrapped in `Some`. In contrast to [`as_ref`](../null-and-references/as-ref-on-const-pointers.md), this does not require
that the value has to be initialized.

### Safety

When calling this method, you have to ensure that *either* the pointer is null *or*
all of the following are true:

* The pointer must be [valid](../../../ptr/ptr-module-validity-and-alignment.md#safety) for reads for `ptr.len() * size_of::<T>()` many bytes,
  and it must be properly aligned. This means in particular:

* The entire memory range of this slice must be contained within a single [allocation](../../../ptr/allocation.md#allocation)!
  Slices can never span across multiple allocations.

* The pointer must be aligned even for zero-length slices. One
  reason for this is that enum layout optimizations may rely on references
  (including slices of any length) being aligned and non-null to distinguish
  them from other data. You can obtain a pointer that is usable as `data`
  for zero-length slices using [`NonNull::dangling()`](../../../ptr/non-null-struct/dangling.md).

* The total size `ptr.len() * size_of::<T>()` of the slice must be no larger than `isize::MAX`.
  See the safety documentation of [`pointer::offset`](../arithmetic/offset-and-byte-offset-on-const-pointers.md#offset).

* You must enforce Rust's aliasing rules, since the returned lifetime `'a` is
  arbitrarily chosen and does not necessarily reflect the actual lifetime of the data.
  In particular, while this reference exists, the memory the pointer points to must
  not get mutated (except inside `UnsafeCell`).

This applies even if the result of this method is unused!

See also [`slice::from_raw_parts`](../../../slice/from-raw-parts-and-from-raw-parts-mut-functions.md).

### Panics during const evaluation

This method will panic during const evaluation if the pointer cannot be
determined to be null or not. See [`is_null`](../null-and-references/is-null.md) for more information.

### See Also

For the mutable counterpart see [`as_uninit_slice_mut`](as-uninit-slice-mut.md).

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L1533), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
