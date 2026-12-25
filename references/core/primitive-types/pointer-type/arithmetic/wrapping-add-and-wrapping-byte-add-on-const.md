# `*const T`: `wrapping_add` and `wrapping_byte_add`

## `wrapping_add`

```rust
#[must_use = "returns a new pointer rather than modifying its argument"]
pub const fn wrapping_add(self, count: usize) -> Self
where
    T: Sized,
```

`impl<T: PointeeSized> *const T`. Stable since 1.26.0; const since 1.61.0.

Adds an unsigned offset to a pointer using wrapping arithmetic.

`count` is in units of T; e.g., a `count` of 3 represents a pointer
offset of `3 * size_of::<T>()` bytes.

### Safety

This operation itself is always safe, but using the resulting pointer is not.

The resulting pointer "remembers" the [allocation](../../../ptr/allocation.md#allocation) that `self` points to; it must not
be used to read or write other allocations.

In other words, `let z = x.wrapping_add((y as usize) - (x as usize))` does *not* make `z`
the same as `y` even if we assume `T` has size `1` and there is no overflow: `z` is still
attached to the object `x` is attached to, and dereferencing it is Undefined Behavior unless
`x` and `y` point into the same allocation.

Compared to [`add`](add-and-byte-add-on-const-pointers.md#add), this method basically delays the requirement of staying within the
same allocation: [`add`](add-and-byte-add-on-const-pointers.md#add) is immediate Undefined Behavior when crossing object
boundaries; `wrapping_add` produces a pointer but still leads to Undefined Behavior if a
pointer is dereferenced when it is out-of-bounds of the object it is attached to. [`add`](add-and-byte-add-on-const-pointers.md#add)
can be optimized better and is thus preferable in performance-sensitive code.

The delayed check only considers the value of the pointer that was dereferenced, not the
intermediate values used during the computation of the final result. For example,
`x.wrapping_add(o).wrapping_sub(o)` is always the same as `x`. In other words, leaving the
allocation and then re-entering it later is permitted.

### Examples

```rust
# use std::fmt::Write;
// Iterate using a raw pointer in increments of two elements
let data = [1u8, 2, 3, 4, 5];
let mut ptr: *const u8 = data.as_ptr();
let step = 2;
let end_rounded_up = ptr.wrapping_add(6);

let mut out = String::new();
while ptr != end_rounded_up {
    unsafe {
        write!(&mut out, "{}, ", *ptr)?;
    }
    ptr = ptr.wrapping_add(step);
}
assert_eq!(out, "1, 3, 5, ");
# std::fmt::Result::Ok(())
```

## `wrapping_byte_add`

```rust
#[must_use]
pub const fn wrapping_byte_add(self, count: usize) -> Self
```

`impl<T: PointeeSized> *const T`. Stable since 1.75.0; const since 1.75.0.

Adds an unsigned offset in bytes to a pointer using wrapping arithmetic.

`count` is in units of bytes.

This is purely a convenience for casting to a `u8` pointer and
using [wrapping_add](#wrapping_add) on it. See that method for documentation.

For non-`Sized` pointees this operation changes only the data pointer,
leaving the metadata untouched.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L1036).
