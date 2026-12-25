# `*const T`: `wrapping_offset` and `wrapping_byte_offset`

## `wrapping_offset`

```rust
#[must_use = "returns a new pointer rather than modifying its argument"]
pub const fn wrapping_offset(self, count: isize) -> *const T
where
    T: Sized,
```

`impl<T: PointeeSized> *const T`. Stable since 1.16.0; const since 1.61.0.

Adds a signed offset to a pointer using wrapping arithmetic.

`count` is in units of T; e.g., a `count` of 3 represents a pointer
offset of `3 * size_of::<T>()` bytes.

### Safety

This operation itself is always safe, but using the resulting pointer is not.

The resulting pointer "remembers" the [allocation](../../../ptr/allocation.md#allocation) that `self` points to
(this is called "[Provenance](../../../ptr/provenance.md#provenance)").
The pointer must not be used to read or write other allocations.

In other words, `let z = x.wrapping_offset((y as isize) - (x as isize))` does *not* make `z`
the same as `y` even if we assume `T` has size `1` and there is no overflow: `z` is still
attached to the object `x` is attached to, and dereferencing it is Undefined Behavior unless
`x` and `y` point into the same allocation.

Compared to [`offset`](offset-and-byte-offset-on-const-pointers.md#offset), this method basically delays the requirement of staying within the
same allocation: [`offset`](offset-and-byte-offset-on-const-pointers.md#offset) is immediate Undefined Behavior when crossing object
boundaries; `wrapping_offset` produces a pointer but still leads to Undefined Behavior if a
pointer is dereferenced when it is out-of-bounds of the object it is attached to. [`offset`](offset-and-byte-offset-on-const-pointers.md#offset)
can be optimized better and is thus preferable in performance-sensitive code.

The delayed check only considers the value of the pointer that was dereferenced, not the
intermediate values used during the computation of the final result. For example,
`x.wrapping_offset(o).wrapping_offset(o.wrapping_neg())` is always the same as `x`. In other
words, leaving the allocation and then re-entering it later is permitted.

### Examples

```rust
# use std::fmt::Write;
// Iterate using a raw pointer in increments of two elements
let data = [1u8, 2, 3, 4, 5];
let mut ptr: *const u8 = data.as_ptr();
let step = 2;
let end_rounded_up = ptr.wrapping_offset(6);

let mut out = String::new();
while ptr != end_rounded_up {
    unsafe {
        write!(&mut out, "{}, ", *ptr)?;
    }
    ptr = ptr.wrapping_offset(step);
}
assert_eq!(out.as_str(), "1, 3, 5, ");
# std::fmt::Result::Ok(())
```

## `wrapping_byte_offset`

```rust
#[must_use]
pub const fn wrapping_byte_offset(self, count: isize) -> Self
```

`impl<T: PointeeSized> *const T`. Stable since 1.75.0; const since 1.75.0.

Adds a signed offset in bytes to a pointer using wrapping arithmetic.

`count` is in units of **bytes**.

This is purely a convenience for casting to a `u8` pointer and
using [wrapping_offset](#wrapping_offset) on it. See that method
for documentation.

For non-`Sized` pointees this operation changes only the data pointer,
leaving the metadata untouched.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L469).
