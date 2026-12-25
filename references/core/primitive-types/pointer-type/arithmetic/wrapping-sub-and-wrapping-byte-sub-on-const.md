# `*const T`: `wrapping_sub` and `wrapping_byte_sub`

## `wrapping_sub`

```rust
#[must_use = "returns a new pointer rather than modifying its argument"]
pub const fn wrapping_sub(self, count: usize) -> Self
where
    T: Sized,
```

`impl<T: PointeeSized> *const T`. Stable since 1.26.0; const since 1.61.0.

Subtracts an unsigned offset from a pointer using wrapping arithmetic.

`count` is in units of T; e.g., a `count` of 3 represents a pointer
offset of `3 * size_of::<T>()` bytes.

### Safety

This operation itself is always safe, but using the resulting pointer is not.

The resulting pointer "remembers" the [allocation](../../../ptr/allocation.md#allocation) that `self` points to; it must not
be used to read or write other allocations.

In other words, `let z = x.wrapping_sub((x as usize) - (y as usize))` does *not* make `z`
the same as `y` even if we assume `T` has size `1` and there is no overflow: `z` is still
attached to the object `x` is attached to, and dereferencing it is Undefined Behavior unless
`x` and `y` point into the same allocation.

Compared to [`sub`](sub-and-byte-sub-on-const-pointers.md#sub), this method basically delays the requirement of staying within the
same allocation: [`sub`](sub-and-byte-sub-on-const-pointers.md#sub) is immediate Undefined Behavior when crossing object
boundaries; `wrapping_sub` produces a pointer but still leads to Undefined Behavior if a
pointer is dereferenced when it is out-of-bounds of the object it is attached to. [`sub`](sub-and-byte-sub-on-const-pointers.md#sub)
can be optimized better and is thus preferable in performance-sensitive code.

[Leaving the allocation and entering it again before the pointer is used](wrapping-add-and-wrapping-byte-add-on-const.md#safety).

### Examples

```rust
# use std::fmt::Write;
// Iterate using a raw pointer in increments of two elements (backwards)
let data = [1u8, 2, 3, 4, 5];
let mut ptr: *const u8 = data.as_ptr();
let start_rounded_down = ptr.wrapping_sub(2);
ptr = ptr.wrapping_add(4);
let step = 2;
let mut out = String::new();
while ptr != start_rounded_down {
    unsafe {
        write!(&mut out, "{}, ", *ptr)?;
    }
    ptr = ptr.wrapping_sub(step);
}
assert_eq!(out, "5, 3, 1, ");
# std::fmt::Result::Ok(())
```

## `wrapping_byte_sub`

```rust
#[must_use]
pub const fn wrapping_byte_sub(self, count: usize) -> Self
```

`impl<T: PointeeSized> *const T`. Stable since 1.75.0; const since 1.75.0.

Subtracts an unsigned offset in bytes from a pointer using wrapping arithmetic.

`count` is in units of bytes.

This is purely a convenience for casting to a `u8` pointer and
using [wrapping_sub](#wrapping_sub) on it. See that method for documentation.

For non-`Sized` pointees this operation changes only the data pointer,
leaving the metadata untouched.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L1115).
