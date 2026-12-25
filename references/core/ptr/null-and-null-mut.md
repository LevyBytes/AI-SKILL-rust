# `std::ptr`: `null` and `null_mut`

## `null`

```rust
#[must_use]
pub const fn null<T: PointeeSized + Thin>() -> *const T
```

`std::ptr::null`, also `core::ptr::null`. Stable since 1.0.0; const since 1.24.0.

Creates a null raw pointer.

This function is equivalent to zero-initializing the pointer:
`MaybeUninit::<*const T>::zeroed().assume_init()`.
The resulting pointer has the address 0.

### Examples

```rust
use std::ptr;

let p: *const i32 = ptr::null();
assert!(p.is_null());
assert_eq!(p as usize, 0); // this pointer has the address 0
```

## `null_mut`

```rust
#[must_use]
pub const fn null_mut<T: PointeeSized + Thin>() -> *mut T
```

`std::ptr::null_mut`, also `core::ptr::null_mut`. Stable since 1.0.0; const since 1.24.0.

Creates a null mutable raw pointer.

This function is equivalent to zero-initializing the pointer:
`MaybeUninit::<*mut T>::zeroed().assume_init()`.
The resulting pointer has the address 0.

### Examples

```rust
use std::ptr;

let p: *mut i32 = ptr::null_mut();
assert!(p.is_null());
assert_eq!(p as usize, 0); // this pointer has the address 0
```

Source: [`ptr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mod.rs#L877).
