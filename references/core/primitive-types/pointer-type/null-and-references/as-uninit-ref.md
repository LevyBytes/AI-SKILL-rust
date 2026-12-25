# `pointer`: `as_uninit_ref` on `*const T` and `*mut T`

## `as_uninit_ref` for `*const T`

```rust
pub const unsafe fn as_uninit_ref<'a>(self) -> Option<&'a MaybeUninit<T>>
where
    T: Sized,
```

`impl<T: PointeeSized> *const T`. Nightly-only: `ptr_as_uninit`.

Returns `None` if the pointer is null, or else returns a shared reference to
the value wrapped in `Some`. In contrast to [`as_ref`](as-ref-on-const-pointers.md), this does not require
that the value has to be initialized.

### Safety

When calling this method, you have to ensure that *either* the pointer is null *or*
the pointer is [convertible to a reference](../../../ptr/pointer-to-reference-conversion.md#pointer-to-reference-conversion).
Note that because the created reference is to `MaybeUninit<T>`, the
source pointer can point to uninitialized memory.

### Panics during const evaluation

This method will panic during const evaluation if the pointer cannot be
determined to be null or not. See [`is_null`](is-null.md) for more information.

### Examples

```rust
#![feature(ptr_as_uninit)]

let ptr: *const u8 = &10u8 as *const u8;

unsafe {
    if let Some(val_back) = ptr.as_uninit_ref() {
        assert_eq!(val_back.assume_init(), 10);
    }
}
```

## `as_uninit_ref` for `*mut T`

```rust
pub const unsafe fn as_uninit_ref<'a>(self) -> Option<&'a MaybeUninit<T>>
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Nightly-only: `ptr_as_uninit`.

Returns `None` if the pointer is null, or else returns a shared reference to
the value wrapped in `Some`. In contrast to [`as_ref`](as-ref-on-mut-pointers.md), this does not require
that the value has to be initialized.

### Safety

When calling this method, you have to ensure that *either* the pointer is null *or*
the pointer is [convertible to a reference](../../../ptr/pointer-to-reference-conversion.md#pointer-to-reference-conversion).
Note that because the created reference is to `MaybeUninit<T>`, the
source pointer can point to uninitialized memory.

### Panics during const evaluation

This method will panic during const evaluation if the pointer cannot be
determined to be null or not. See [`is_null`](is-null.md) for more information.

### See Also

For the mutable counterpart see [`as_uninit_mut`](as-uninit-mut.md).

### Examples

```rust
#![feature(ptr_as_uninit)]

let ptr: *mut u8 = &mut 10u8 as *mut u8;

unsafe {
    if let Some(val_back) = ptr.as_uninit_ref() {
        println!("We got back the value: {}!", val_back.assume_init());
    }
}
```

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L324), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
