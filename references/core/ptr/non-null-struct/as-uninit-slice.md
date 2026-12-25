# `NonNull`: `as_uninit_slice`

```rust
#[must_use]
pub const unsafe fn as_uninit_slice<'a>(self) -> &'a [MaybeUninit<T>]
```

`impl<T> NonNull<[T]>`. Nightly-only: `ptr_as_uninit`.

Returns a shared reference to a slice of possibly uninitialized values. In contrast to
[`as_ref`](as-ref-and-as-mut.md#as_ref), this does not require that the value has to be initialized.

For the mutable counterpart see [`as_uninit_slice_mut`](as-uninit-slice-mut.md).

## Safety

When calling this method, you have to ensure that all of the following is true:

* The pointer must be [valid](../ptr-module-validity-and-alignment.md#safety) for reads for `ptr.len() * size_of::<T>()` many bytes,
  and it must be properly aligned. This means in particular:

    * The entire memory range of this slice must be contained within a single allocation!
      Slices can never span across multiple allocations.

    * [Alignment is required even for slices of length zero](../../primitive-types/pointer-type/raw-slices-and-arrays/as-uninit-slice.md#safety).

* The total size `ptr.len() * size_of::<T>()` of the slice must be no larger than `isize::MAX`.
  See the safety documentation of [`pointer::offset`](../../primitive-types/pointer-type/arithmetic/offset-and-byte-offset-on-const-pointers.md#offset).

* You must enforce Rust's aliasing rules, since the returned lifetime `'a` is
  arbitrarily chosen and does not necessarily reflect the actual lifetime of the data.
  In particular, while this reference exists, the memory the pointer points to must
  not get mutated (except inside `UnsafeCell`).

This applies even if the result of this method is unused!

See also [`slice::from_raw_parts`](../../slice/from-raw-parts-and-from-raw-parts-mut-functions.md).

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L1516).
