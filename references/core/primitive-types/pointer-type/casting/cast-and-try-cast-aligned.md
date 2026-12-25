# `pointer`: `cast` and `try_cast_aligned`

## `cast` for `*const T`

```rust
pub const fn cast<U>(self) -> *const U
```

`impl<T: PointeeSized> *const T`. Stable since 1.38.0; const since 1.38.0.

Casts to a pointer of another type.

## `cast` for `*mut T`

```rust
pub const fn cast<U>(self) -> *mut U
```

`impl<T: PointeeSized> *mut T`. Stable since 1.38.0; const since 1.38.0.

Casts to a pointer of another type.

## `try_cast_aligned` for `*const T`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub fn try_cast_aligned<U>(self) -> Option<*const U>
```

`impl<T: PointeeSized> *const T`. Nightly-only: `pointer_try_cast_aligned`.

Try to cast to a pointer of another type by checking alignment.

If the pointer is properly aligned to the target type, it will be
cast to the target type. Otherwise, `None` is returned.

### Examples

```rust
#![feature(pointer_try_cast_aligned)]

let x = 0u64;

let aligned: *const u64 = &x;
let unaligned = unsafe { aligned.byte_add(1) };

assert!(aligned.try_cast_aligned::<u32>().is_some());
assert!(unaligned.try_cast_aligned::<u32>().is_none());
```

## `try_cast_aligned` for `*mut T`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub fn try_cast_aligned<U>(self) -> Option<*mut U>
```

`impl<T: PointeeSized> *mut T`. Nightly-only: `pointer_try_cast_aligned`.

Try to cast to a pointer of another type by checking alignment.

If the pointer is properly aligned to the target type, it will be
cast to the target type. Otherwise, `None` is returned.

### Examples

```rust
#![feature(pointer_try_cast_aligned)]

let mut x = 0u64;

let aligned: *mut u64 = &mut x;
let unaligned = unsafe { aligned.byte_add(1) };

assert!(aligned.try_cast_aligned::<u32>().is_some());
assert!(unaligned.try_cast_aligned::<u32>().is_none());
```

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L48), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
