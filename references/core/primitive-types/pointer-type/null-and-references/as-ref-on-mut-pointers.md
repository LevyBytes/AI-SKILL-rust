# `*mut T`: `as_ref`

```rust
pub const unsafe fn as_ref<'a>(self) -> Option<&'a T>
```

`impl<T: PointeeSized> *mut T`. Stable since 1.9.0; const since 1.84.0.

Returns `None` if the pointer is null, or else returns a shared reference to
the value wrapped in `Some`. If the value may be uninitialized, [`as_uninit_ref`](as-uninit-ref.md)
must be used instead. If the value is known to be non-null, [`as_ref_unchecked`](as-ref-unchecked-and-as-mut-unchecked.md)
can be used instead.

## Safety

When calling this method, you have to ensure that *either* the pointer is null *or*
the pointer is [convertible to a reference](../../../ptr/pointer-to-reference-conversion.md#pointer-to-reference-conversion).

## Panics during const evaluation

This method will panic during const evaluation if the pointer cannot be
determined to be null or not. See [`is_null`](is-null.md) for more information.

## Null-unchecked version

If you are sure the pointer can never be null, you can use `as_ref_unchecked` which returns
`&T` instead of `Option<&T>`.

```rust
let ptr: *mut u8 = &mut 10u8 as *mut u8;

unsafe {
    let val_back = ptr.as_ref_unchecked();
    println!("We got back the value: {val_back}!");
}
```

## Examples

```rust
let ptr: *mut u8 = &mut 10u8 as *mut u8;

unsafe {
    if let Some(val_back) = ptr.as_ref() {
        println!("We got back the value: {val_back}!");
    }
}
```

## See Also

For the mutable counterpart see [`as_mut`](as-mut.md).

Source: [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs#L263).
