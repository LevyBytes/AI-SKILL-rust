# `std::mem`: deprecated `min_align_of` and `min_align_of_val`

## `min_align_of`

```rust
#[must_use]
pub fn min_align_of<T>() -> usize
```

`std::mem::min_align_of`, also `core::mem::min_align_of`. Stable since 1.0.0. Deprecated since 1.2.0: use `align_of` instead.

Returns the [ABI](https://en.wikipedia.org/wiki/Application_binary_interface)-required minimum alignment of a type in bytes.

Every reference to a value of the type `T` must be a multiple of this number.

This is the alignment used for struct fields. It may be smaller than the preferred alignment.

### Examples

```rust
# #![allow(deprecated)]
use std::mem;

assert_eq!(4, mem::min_align_of::<i32>());
```

## `min_align_of_val`

```rust
#[must_use]
pub fn min_align_of_val<T: ?Sized>(val: &T) -> usize
```

`std::mem::min_align_of_val`, also `core::mem::min_align_of_val`. Stable since 1.0.0. Deprecated since 1.2.0: use `align_of_val` instead.

Returns the [ABI](https://en.wikipedia.org/wiki/Application_binary_interface)-required minimum alignment of the type of the value that `val` points to in
bytes.

Every reference to a value of the type `T` must be a multiple of this number.

### Examples

```rust
# #![allow(deprecated)]
use std::mem;

assert_eq!(4, mem::min_align_of_val(&5i32));
```

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs#L491).
