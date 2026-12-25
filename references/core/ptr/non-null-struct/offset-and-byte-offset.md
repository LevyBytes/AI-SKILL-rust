# `NonNull`: `offset` and `byte_offset`

## `offset`

```rust
#[must_use = "returns a new pointer rather than modifying its argument"]
pub const unsafe fn offset(self, count: isize) -> Self
where
    T: Sized,
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0; const since 1.80.0.

Adds a signed offset to a pointer.

`count` is in units of T; e.g., a `count` of 3 represents a pointer
offset of `3 * size_of::<T>()` bytes.

### Safety

If any of the following conditions are violated, the result is Undefined Behavior:

* The offset in bytes, `count * size_of::<T>()`, computed on mathematical integers (without
"wrapping around"), must fit in an `isize`.

* Let `result` be `self.addr() + count * size_of::<T>()`, computed on mathematical integers.
This must fit in a `usize`.

* [Bounds for a non-zero offset: one allocation holds the whole range between `self` and `result`](../../primitive-types/pointer-type/arithmetic/offset-and-byte-offset-on-const-pointers.md#safety).

[Largest allocation, and why `offset` up to the length of a `Vec` is always safe](../../primitive-types/pointer-type/arithmetic/offset-and-byte-offset-on-const-pointers.md#safety).

### Examples

```rust
use std::ptr::NonNull;

let mut s = [1, 2, 3];
let ptr: NonNull<u32> = NonNull::new(s.as_mut_ptr()).unwrap();

unsafe {
    println!("{}", ptr.offset(1).read());
    println!("{}", ptr.offset(2).read());
}
```

## `byte_offset`

```rust
#[must_use]
pub const unsafe fn byte_offset(self, count: isize) -> Self
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0; const since 1.80.0.

Calculates the offset from a pointer in bytes.

`count` is in units of **bytes**.

This is purely a convenience for casting to a `u8` pointer and
using [offset](../../primitive-types/pointer-type/arithmetic/offset-and-byte-offset-on-const-pointers.md#offset) on it. See that method for documentation
and safety requirements.

For non-`Sized` pointees this operation changes only the data pointer,
leaving the metadata untouched.

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L564).
