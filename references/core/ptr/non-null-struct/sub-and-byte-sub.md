# `NonNull`: `sub` and `byte_sub`

## `sub`

```rust
#[must_use = "returns a new pointer rather than modifying its argument"]
pub const unsafe fn sub(self, count: usize) -> Self
where
    T: Sized,
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0; const since 1.80.0.

Subtracts an unsigned offset from a pointer.

[Backward only: when to use `offset` instead of `sub`](../../primitive-types/pointer-type/arithmetic/sub-and-byte-sub-on-const-pointers.md#sub); [`offset`](offset-and-byte-offset.md#offset).

`count` is in units of T; e.g., a `count` of 3 represents a pointer
offset of `3 * size_of::<T>()` bytes.

### Safety

If any of the following conditions are violated, the result is Undefined Behavior:

* The offset in bytes, `count * size_of::<T>()`, computed on mathematical integers (without
  "wrapping around"), must fit in an `isize`.

* Let `result` be `self.addr() - count * size_of::<T>()`, computed on mathematical integers.
This must fit in a `usize`.

* [Bounds for a non-zero offset: one allocation holds the whole range from `result` to `self`](../../primitive-types/pointer-type/arithmetic/sub-and-byte-sub-on-const-pointers.md#safety).

[Largest allocation, and what follows for the conditions above](../../primitive-types/pointer-type/arithmetic/sub-and-byte-sub-on-const-pointers.md#safety).

### Examples

```rust
use std::ptr::NonNull;

let s: &str = "123";

unsafe {
    let end: NonNull<u8> = NonNull::new(s.as_ptr().cast_mut()).unwrap().add(3);
    println!("{}", end.sub(1).read() as char);
    println!("{}", end.sub(2).read() as char);
}
```

## `byte_sub`

```rust
#[must_use]
pub const unsafe fn byte_sub(self, count: usize) -> Self
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0; const since 1.80.0.

Calculates the offset from a pointer in bytes (convenience for
`.byte_offset((count as isize).wrapping_neg())`).

`count` is in units of bytes.

This is purely a convenience for casting to a `u8` pointer and
using [`sub`](#sub) on it. See that method for documentation
and safety requirements.

For non-`Sized` pointees this operation changes only the data pointer,
leaving the metadata untouched.

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L674).
