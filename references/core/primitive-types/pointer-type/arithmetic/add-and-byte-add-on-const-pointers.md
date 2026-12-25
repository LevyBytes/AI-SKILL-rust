# `*const T`: `add` and `byte_add`

## `add`

```rust
#[must_use = "returns a new pointer rather than modifying its argument"]
pub const unsafe fn add(self, count: usize) -> Self
where
    T: Sized,
```

`impl<T: PointeeSized> *const T`. Stable since 1.26.0; const since 1.61.0.

Adds an unsigned offset to a pointer.

This can only move the pointer forward (or not move it). If you need to move forward or
backward depending on the value, then you might want [`offset`](offset-and-byte-offset-on-const-pointers.md#offset) instead
which takes a signed offset.

`count` is in units of T; e.g., a `count` of 3 represents a pointer
offset of `3 * size_of::<T>()` bytes.

### Safety

If any of the following conditions are violated, the result is Undefined Behavior:

* The offset in bytes, `count * size_of::<T>()`, computed on mathematical integers (without
"wrapping around"), must fit in an `isize`.

* Let `result` be `self.addr() + count * size_of::<T>()`, computed on mathematical integers.
This must fit in a `usize`.

* If the computed offset is non-zero, then `self` must be [derived from](../../../ptr/provenance.md#provenance) a pointer to some
[allocation](../../../ptr/allocation.md#allocation), and the entire memory range between `self` and `result`
(i.e., `self.addr()..result`) must be in bounds of that allocation.

Allocations can never be larger than `isize::MAX` bytes and they can only contain addresses
representable by `usize`, so technically the last condition implies the first two. This implies, for
instance, that `vec.as_ptr().add(vec.len())` (for `vec: Vec<T>`) is always safe.

Consider using [`wrapping_add`](wrapping-add-and-wrapping-byte-add-on-const.md#wrapping_add) instead if these constraints are
difficult to satisfy. The only advantage of this method is that it
enables more aggressive compiler optimizations.

### Examples

```rust
let s: &str = "123";
let ptr: *const u8 = s.as_ptr();

unsafe {
    assert_eq!(*ptr.add(1), b'2');
    assert_eq!(*ptr.add(2), b'3');
}
```

## `byte_add`

```rust
#[must_use]
pub const unsafe fn byte_add(self, count: usize) -> Self
```

`impl<T: PointeeSized> *const T`. Stable since 1.75.0; const since 1.75.0.

Adds an unsigned offset in bytes to a pointer.

`count` is in units of bytes.

This is purely a convenience for casting to a `u8` pointer and
using [add](#add) on it. See that method for documentation
and safety requirements.

For non-`Sized` pointees this operation changes only the data pointer,
leaving the metadata untouched.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L838).
