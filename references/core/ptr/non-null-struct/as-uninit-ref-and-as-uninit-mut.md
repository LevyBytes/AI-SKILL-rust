# `NonNull`: `as_uninit_ref` and `as_uninit_mut`

## `as_uninit_ref`

```rust
#[must_use]
pub const unsafe fn as_uninit_ref<'a>(self) -> &'a MaybeUninit<T>
```

`impl<T: Sized> NonNull<T>`. Nightly-only: `ptr_as_uninit`.

Returns a shared references to the value. In contrast to [`as_ref`](as-ref-and-as-mut.md#as_ref), this does not require
that the value has to be initialized.

For the mutable counterpart see [`as_uninit_mut`](#as_uninit_mut).

### Safety

When calling this method, you have to ensure that
the pointer is [convertible to a reference](../pointer-to-reference-conversion.md#pointer-to-reference-conversion).
Note that because the created reference is to `MaybeUninit<T>`, the
source pointer can point to uninitialized memory.

## `as_uninit_mut`

```rust
#[must_use]
pub const unsafe fn as_uninit_mut<'a>(self) -> &'a mut MaybeUninit<T>
```

`impl<T: Sized> NonNull<T>`. Nightly-only: `ptr_as_uninit`.

Returns a unique references to the value. In contrast to [`as_mut`](as-ref-and-as-mut.md#as_mut), this does not require
that the value has to be initialized.

For the shared counterpart see [`as_uninit_ref`](#as_uninit_ref).

### Safety

When calling this method, you have to ensure that
the pointer is [convertible to a reference](../pointer-to-reference-conversion.md#pointer-to-reference-conversion).
Note that because the created reference is to `MaybeUninit<T>`, the
source pointer can point to uninitialized memory.

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L170).
