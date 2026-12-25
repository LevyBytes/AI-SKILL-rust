# `*mut [T]`: `as_uninit_slice_mut`

```rust
pub const unsafe fn as_uninit_slice_mut<'a>(self) -> Option<&'a mut [MaybeUninit<T>]>
```

`impl<T> *mut [T]`. Nightly-only: `ptr_as_uninit`.

Returns `None` if the pointer is null, or else returns a unique slice to
the value wrapped in `Some`. In contrast to [`as_mut`](../null-and-references/as-mut.md), this does not require
that the value has to be initialized.

For the shared counterpart see [`as_uninit_slice`](as-uninit-slice.md).

## Safety

When calling this method, you have to ensure that *either* the pointer is null *or*
all of the following is true:

* The pointer must be [valid](../../../ptr/ptr-module-validity-and-alignment.md#safety) for reads and writes for `ptr.len() * size_of::<T>()`
  many bytes, and it must be properly aligned. This means in particular:

    * The entire memory range of this slice must be contained within a single [allocation](../../../ptr/allocation.md#allocation)!
      Slices can never span across multiple allocations.

    * [Alignment is required even for slices of length zero](as-uninit-slice.md#safety).

* The total size `ptr.len() * size_of::<T>()` of the slice must be no larger than `isize::MAX`.
  See the safety documentation of [`pointer::offset`](../arithmetic/offset-and-byte-offset-on-const-pointers.md#offset).

* You must enforce Rust's aliasing rules, since the returned lifetime `'a` is
  arbitrarily chosen and does not necessarily reflect the actual lifetime of the data.
  In particular, while this reference exists, the memory the pointer points to must
  not get accessed (read or written) through any other pointer.

This applies even if the result of this method is unused!

See also [`slice::from_raw_parts_mut`](../../../slice/from-raw-parts-and-from-raw-parts-mut-functions.md).

## Panics during const evaluation

This method will panic during const evaluation if the pointer cannot be
determined to be null or not. See [`is_null`](../null-and-references/is-null.md) for more information.

Source: [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs#L1973).
