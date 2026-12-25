# `NonNull`: `as_ref` and `as_mut`

## `as_ref`

```rust
#[must_use]
pub const unsafe fn as_ref<'a>(&self) -> &'a T
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.25.0; const since 1.73.0.

Returns a shared reference to the value. If the value may be uninitialized, [`as_uninit_ref`](as-uninit-ref-and-as-uninit-mut.md#as_uninit_ref)
must be used instead.

For the mutable counterpart see [`as_mut`](#as_mut).

### Safety

When calling this method, you have to ensure that
the pointer is [convertible to a reference](../pointer-to-reference-conversion.md#pointer-to-reference-conversion).

### Examples

```rust
use std::ptr::NonNull;

let mut x = 0u32;
let ptr = NonNull::new(&mut x as *mut _).expect("pointer should not be null");

let ref_x = unsafe { ptr.as_ref() };
println!("{ref_x}");
```

## `as_mut`

```rust
#[must_use]
pub const unsafe fn as_mut<'a>(&mut self) -> &'a mut T
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.25.0; const since 1.83.0.

Returns a unique reference to the value. If the value may be uninitialized, [`as_uninit_mut`](as-uninit-ref-and-as-uninit-mut.md#as_uninit_mut)
must be used instead.

For the shared counterpart see [`as_ref`](#as_ref).

### Safety

When calling this method, you have to ensure that
the pointer is [convertible to a reference](../pointer-to-reference-conversion.md#pointer-to-reference-conversion).

### Examples

```rust
use std::ptr::NonNull;

let mut x = 0u32;
let mut ptr = NonNull::new(&mut x).expect("pointer should not be null");

let x_ref = unsafe { ptr.as_mut() };
assert_eq!(*x_ref, 0);
*x_ref += 2;
assert_eq!(*x_ref, 2);
```

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L450).
