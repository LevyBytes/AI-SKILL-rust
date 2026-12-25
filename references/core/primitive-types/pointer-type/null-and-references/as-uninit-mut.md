# `*mut T`: `as_uninit_mut`

```rust
pub const unsafe fn as_uninit_mut<'a>(self) -> Option<&'a mut MaybeUninit<T>>
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Nightly-only: `ptr_as_uninit`.

Returns `None` if the pointer is null, or else returns a unique reference to
the value wrapped in `Some`. In contrast to [`as_mut`](as-mut.md), this does not require
that the value has to be initialized.

For the shared counterpart see [`as_uninit_ref`](as-uninit-ref.md).

## Safety

When calling this method, you have to ensure that *either* the pointer is null *or*
the pointer is [convertible to a reference](../../../ptr/pointer-to-reference-conversion.md#pointer-to-reference-conversion).
Note that because the created reference is to `MaybeUninit<T>`, the
source pointer can point to uninitialized memory.

## Panics during const evaluation

This method will panic during const evaluation if the pointer cannot be
determined to be null or not. See [`is_null`](is-null.md) for more information.

Source: [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs#L652).
