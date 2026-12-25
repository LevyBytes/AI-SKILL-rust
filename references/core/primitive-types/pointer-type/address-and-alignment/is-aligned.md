# `pointer`: `is_aligned` on `*const T` and `*mut T`

## `is_aligned` for `*const T`

```rust
#[must_use]
pub fn is_aligned(self) -> bool
where
    T: Sized,
```

`impl<T: PointeeSized> *const T`. Stable since 1.79.0.

Returns whether the pointer is properly aligned for `T`.

### Examples

```rust
// On some platforms, the alignment of i32 is less than 4.
#[repr(align(4))]
struct AlignedI32(i32);

let data = AlignedI32(42);
let ptr = &data as *const AlignedI32;

assert!(ptr.is_aligned());
assert!(!ptr.wrapping_byte_add(1).is_aligned());
```

## `is_aligned` for `*mut T`

```rust
#[must_use]
pub fn is_aligned(self) -> bool
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Stable since 1.79.0.

Returns whether the pointer is properly aligned for `T`.

### Examples

```rust
// On some platforms, the alignment of i32 is less than 4.
#[repr(align(4))]
struct AlignedI32(i32);

let mut data = AlignedI32(42);
let ptr = &mut data as *mut AlignedI32;

assert!(ptr.is_aligned());
assert!(!ptr.wrapping_byte_add(1).is_aligned());
```

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L1316), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
