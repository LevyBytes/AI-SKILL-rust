# `*const [T]` and `*mut [T]`: `get_unchecked` and `get_unchecked_mut`

## `get_unchecked`

```rust
pub const unsafe fn get_unchecked<I>(self, index: I) -> *const I::Output
where
    I: SliceIndex<[T]>,
```

`impl<T> *const [T]`. Nightly-only: `slice_ptr_get`; const is nightly-only: `const_index`.

Returns a raw pointer to an element or subslice, without doing bounds
checking.

Calling this method with an [out-of-bounds index](../arithmetic/add-and-byte-add-on-const-pointers.md#add) or when `self` is not dereferenceable
is *[undefined behavior](../../../../language/unsafety/behavior-considered-undefined.md)* even if the resulting pointer is not used.

### Examples

```rust
#![feature(slice_ptr_get)]

let x = &[1, 2, 4] as *const [i32];

unsafe {
    assert_eq!(x.get_unchecked(1), x.as_ptr().add(1));
}
```

## `get_unchecked_mut`

```rust
pub const unsafe fn get_unchecked_mut<I>(self, index: I) -> *mut I::Output
where
    I: SliceIndex<[T]>,
```

`impl<T> *mut [T]`. Nightly-only: `slice_ptr_get`; const is nightly-only: `const_index`.

Returns a raw pointer to an element or subslice, without doing bounds
checking.

Calling this method with an [out-of-bounds index](../arithmetic/add-and-byte-add-on-const-pointers.md#add) or when `self` is not dereferenceable
is *[undefined behavior](../../../../language/unsafety/behavior-considered-undefined.md)* even if the resulting pointer is not used.

### Examples

```rust
#![feature(slice_ptr_get)]

let x = &mut [1, 2, 4] as *mut [i32];

unsafe {
    assert_eq!(x.get_unchecked_mut(1), x.as_mut_ptr().add(1));
}
```

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L1522), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
