# `pointer`: `as_ref_unchecked` and `as_mut_unchecked`

## `as_ref_unchecked` for `*const T`

```rust
#[must_use]
pub const unsafe fn as_ref_unchecked<'a>(self) -> &'a T
```

`impl<T: PointeeSized> *const T`. Stable since 1.95.0; const since 1.95.0.

Returns a shared reference to the value behind the pointer.
If the pointer may be null or the value may be uninitialized, [`as_uninit_ref`](as-uninit-ref.md) must be used instead.
If the pointer may be null, but the value is known to have been initialized, [`as_ref`](as-ref-on-const-pointers.md) must be used instead.

### Safety

When calling this method, you have to ensure that
the pointer is [convertible to a reference](../../../ptr/pointer-to-reference-conversion.md#pointer-to-reference-conversion).

### Examples

```rust
let ptr: *const u8 = &10u8 as *const u8;

unsafe {
    assert_eq!(ptr.as_ref_unchecked(), &10);
}
```

## `as_ref_unchecked` for `*mut T`

```rust
#[must_use]
pub const unsafe fn as_ref_unchecked<'a>(self) -> &'a T
```

`impl<T: PointeeSized> *mut T`. Stable since 1.95.0; const since 1.95.0.

Returns a shared reference to the value behind the pointer.
If the pointer may be null or the value may be uninitialized, [`as_uninit_ref`](as-uninit-ref.md) must be used instead.
If the pointer may be null, but the value is known to have been initialized, [`as_ref`](as-ref-on-const-pointers.md) must be used instead.

For the mutable counterpart see [`as_mut_unchecked`](#as_mut_unchecked).

### Safety

When calling this method, you have to ensure that the pointer is [convertible to a reference](../../../ptr/pointer-to-reference-conversion.md#pointer-to-reference-conversion).

### Examples

```rust
let ptr: *mut u8 = &mut 10u8 as *mut u8;

unsafe {
    println!("We got back the value: {}!", ptr.as_ref_unchecked());
}
```

## `as_mut_unchecked`

```rust
#[must_use]
pub const unsafe fn as_mut_unchecked<'a>(self) -> &'a mut T
```

`impl<T: PointeeSized> *mut T`. Stable since 1.95.0; const since 1.95.0.

Returns a unique reference to the value behind the pointer.
If the pointer may be null or the value may be uninitialized, [`as_uninit_mut`](as-uninit-mut.md) must be used instead.
If the pointer may be null, but the value is known to have been initialized, [`as_mut`](as-mut.md) must be used instead.

For the shared counterpart see `as_ref_unchecked`.

### Safety

When calling this method, you have to ensure that
the pointer is [convertible to a reference](../../../ptr/pointer-to-reference-conversion.md#pointer-to-reference-conversion).

### Examples

```rust
let mut s = [1, 2, 3];
let ptr: *mut u32 = s.as_mut_ptr();
let first_value = unsafe { ptr.as_mut_unchecked() };
*first_value = 4;
# assert_eq!(s, [4, 2, 3]);
println!("{s:?}"); // It'll print: "[4, 2, 3]".
```

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L299), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
