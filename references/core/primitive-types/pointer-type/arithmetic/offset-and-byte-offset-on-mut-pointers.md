# `*mut T`: `offset` and `byte_offset`

## `offset` for `*mut T`

```rust
#[must_use = "returns a new pointer rather than modifying its argument"]
pub const unsafe fn offset(self, count: isize) -> *mut T
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Stable since 1.0.0; const since 1.61.0.

Adds a signed offset to a pointer.

`count` is in units of T; e.g., a `count` of 3 represents a pointer
offset of `3 * size_of::<T>()` bytes.

### Safety

If any of the following conditions are violated, the result is Undefined Behavior:

* The offset in bytes, `count * size_of::<T>()`, computed on mathematical integers (without
"wrapping around"), must fit in an `isize`.

* Let `result` be `self.addr() + count * size_of::<T>()`, computed on mathematical integers.
This must fit in a `usize`.

* [Bounds for a non-zero offset: one allocation holds the whole range between `self` and `result`](offset-and-byte-offset-on-const-pointers.md#safety).

[Largest allocation, and why `offset` up to the length of a `Vec` is always safe](offset-and-byte-offset-on-const-pointers.md#safety).

Consider using [`wrapping_offset`](wrapping-offset-and-wrapping-byte-offset-on-const.md#wrapping_offset) instead if these constraints are
difficult to satisfy. The only advantage of this method is that it
enables more aggressive compiler optimizations.

### Examples

```rust
let mut s = [1, 2, 3];
let ptr: *mut u32 = s.as_mut_ptr();

unsafe {
    assert_eq!(2, *ptr.offset(1));
    assert_eq!(3, *ptr.offset(2));
}
```

## `byte_offset` for `*mut T`

```rust
#[must_use]
pub const unsafe fn byte_offset(self, count: isize) -> Self
```

`impl<T: PointeeSized> *mut T`. Stable since 1.75.0; const since 1.75.0.

Adds a signed offset in bytes to a pointer.

`count` is in units of **bytes**.

This is purely a convenience for casting to a `u8` pointer and
using [offset](offset-and-byte-offset-on-const-pointers.md#offset) on it. See that method for documentation
and safety requirements.

For non-`Sized` pointees this operation changes only the data pointer,
leaving the metadata untouched.

Source: [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs#L357).
