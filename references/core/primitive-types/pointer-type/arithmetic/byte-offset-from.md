# `pointer`: `byte_offset_from` on `*const T` and `*mut T`

## `byte_offset_from` for `*const T`

```rust
pub const unsafe fn byte_offset_from<U: ?Sized>(self, origin: *const U) -> isize
```

`impl<T: PointeeSized> *const T`. Stable since 1.75.0; const since 1.75.0.

Calculates the distance between two pointers within the same allocation. The returned value is in
units of **bytes**.

This is purely a convenience for casting to a `u8` pointer and
using [`offset_from`](offset-from-on-const-pointers.md) on it. See that method for
documentation and safety requirements.

For non-`Sized` pointees this operation considers only the data pointers,
ignoring the metadata.

## `byte_offset_from` for `*mut T`

```rust
pub const unsafe fn byte_offset_from<U: ?Sized>(self, origin: *const U) -> isize
```

`impl<T: PointeeSized> *mut T`. Stable since 1.75.0; const since 1.75.0.

Calculates the distance between two pointers within the same allocation. The returned value is in
units of **bytes**.

This is purely a convenience for casting to a `u8` pointer and
using [`offset_from`](offset-from-on-const-pointers.md) on it. See that method for
documentation and safety requirements.

For non-`Sized` pointees this operation considers only the data pointers,
ignoring the metadata.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L640), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
