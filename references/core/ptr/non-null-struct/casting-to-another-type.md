# `NonNull`: `cast`, `try_cast_aligned` and `cast_array`

## `cast_array`

```rust
pub const fn cast_array<const N: usize>(self) -> NonNull<[T; N]>
```

`impl<T: Sized> NonNull<T>`. Nightly-only: `ptr_cast_array`.

Casts from a pointer-to-`T` to a pointer-to-`[T; N]`.

## `cast`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn cast<U>(self) -> NonNull<U>
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.27.0; const since 1.36.0.

Casts to a pointer of another type.

### Examples

```rust
use std::ptr::NonNull;

let mut x = 0u32;
let ptr = NonNull::new(&mut x as *mut _).expect("pointer should not be null");

let casted_ptr = ptr.cast::<i8>();
let raw_ptr: *mut i8 = casted_ptr.as_ptr();
```

## `try_cast_aligned`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub fn try_cast_aligned<U>(self) -> Option<NonNull<U>>
```

`impl<T: PointeeSized> NonNull<T>`. Nightly-only: `pointer_try_cast_aligned`.

Try to cast to a pointer of another type by checking alignment.

If the pointer is properly aligned to the target type, it will be
cast to the target type. Otherwise, `None` is returned.

### Examples

```rust
#![feature(pointer_try_cast_aligned)]
use std::ptr::NonNull;

let mut x = 0u64;

let aligned = NonNull::from_mut(&mut x);
let unaligned = unsafe { aligned.byte_add(1) };

assert!(aligned.try_cast_aligned::<u32>().is_some());
assert!(unaligned.try_cast_aligned::<u32>().is_none());
```

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L202).
