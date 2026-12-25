# `NonNull`: `byte_offset_from` and `byte_offset_from_unsigned`

## `byte_offset_from`

```rust
pub const unsafe fn byte_offset_from<U: ?Sized>(self, origin: NonNull<U>) -> isize
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0; const since 1.80.0.

Calculates the distance between two pointers within the same allocation. The returned value is in
units of **bytes**.

This is purely a convenience for casting to a `u8` pointer and
using [`offset_from`](offset-from.md) on it. See that method for
documentation and safety requirements.

For non-`Sized` pointees this operation considers only the data pointers,
ignoring the metadata.

## `byte_offset_from_unsigned`

```rust
pub const unsafe fn byte_offset_from_unsigned<U: ?Sized>(
    self,
    origin: NonNull<U>,
) -> usize
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.87.0; const since 1.87.0.

[Distance in bytes, when `self` is not below `origin`](../../primitive-types/pointer-type/arithmetic/offset-from-unsigned-on-const-pointers.md#byte_offset_from_unsigned).

This is purely a convenience for casting to a `u8` pointer and
using [`offset_from_unsigned`](offset-from-unsigned.md) on it.
See that method for documentation and safety requirements.

For non-`Sized` pointees this operation considers only the data pointers,
ignoring the metadata.

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L823).
