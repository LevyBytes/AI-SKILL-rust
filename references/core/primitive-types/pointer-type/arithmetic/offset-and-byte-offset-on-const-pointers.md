# `*const T`: `offset` and `byte_offset`

## `offset`

```rust
#[must_use = "returns a new pointer rather than modifying its argument"]
pub const unsafe fn offset(self, count: isize) -> *const T
where
    T: Sized,
```

`impl<T: PointeeSized> *const T`. Stable since 1.0.0; const since 1.61.0.

Adds a signed offset to a pointer.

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
(i.e., `min(self.addr(), result)..max(self.addr(), result)`)
must be in bounds of that allocation.

Allocations can never be larger than `isize::MAX` bytes and they can only contain addresses
representable by `usize`, so technically the last condition implies the first two. This implies, for
instance, that `vec.as_ptr().offset(vec.len() as isize)` (for `vec: Vec<T>`) is always safe.

Consider using [`wrapping_offset`](wrapping-offset-and-wrapping-byte-offset-on-const.md#wrapping_offset) instead if these constraints are
difficult to satisfy. The only advantage of this method is that it
enables more aggressive compiler optimizations.

### Examples

```rust
let s: &str = "123";
let ptr: *const u8 = s.as_ptr();

unsafe {
    assert_eq!(*ptr.offset(1) as char, '2');
    assert_eq!(*ptr.offset(2) as char, '3');
}
```

## `byte_offset`

```rust
#[must_use]
pub const unsafe fn byte_offset(self, count: isize) -> Self
```

`impl<T: PointeeSized> *const T`. Stable since 1.75.0; const since 1.75.0.

Adds a signed offset in bytes to a pointer.

`count` is in units of **bytes**.

This is purely a convenience for casting to a `u8` pointer and
using [offset](#offset) on it. See that method for documentation
and safety requirements.

For non-`Sized` pointees this operation changes only the data pointer,
leaving the metadata untouched.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L355).
