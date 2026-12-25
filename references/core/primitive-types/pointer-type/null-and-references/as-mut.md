# `*mut T`: `as_mut`

```rust
pub const unsafe fn as_mut<'a>(self) -> Option<&'a mut T>
```

`impl<T: PointeeSized> *mut T`. Stable since 1.9.0; const since 1.84.0.

Returns `None` if the pointer is null, or else returns a unique reference to
the value wrapped in `Some`. If the value may be uninitialized, [`as_uninit_mut`](as-uninit-mut.md)
must be used instead. If the value is known to be non-null, [`as_mut_unchecked`](as-ref-unchecked-and-as-mut-unchecked.md#as_mut_unchecked)
can be used instead.

For the shared counterpart see [`as_ref`](as-ref-on-mut-pointers.md).

## Safety

When calling this method, you have to ensure that *either*
the pointer is null *or*
the pointer is [convertible to a reference](../../../ptr/pointer-to-reference-conversion.md#pointer-to-reference-conversion).

## Panics during const evaluation

This method will panic during const evaluation if the pointer cannot be
determined to be null or not. See [`is_null`](is-null.md) for more information.

## Examples

```rust
let mut s = [1, 2, 3];
let ptr: *mut u32 = s.as_mut_ptr();
let first_value = unsafe { ptr.as_mut().unwrap() };
*first_value = 4;
# assert_eq!(s, [4, 2, 3]);
println!("{s:?}"); // It'll print: "[4, 2, 3]".
```

## Null-unchecked version

If you are sure the pointer can never be null, you can use `as_mut_unchecked` which returns
`&mut T` instead of `Option<&mut T>`.

```rust
let mut s = [1, 2, 3];
let ptr: *mut u32 = s.as_mut_ptr();
let first_value = unsafe { ptr.as_mut_unchecked() };
*first_value = 4;
# assert_eq!(s, [4, 2, 3]);
println!("{s:?}"); // It'll print: "[4, 2, 3]".
```

Source: [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs#L588).
