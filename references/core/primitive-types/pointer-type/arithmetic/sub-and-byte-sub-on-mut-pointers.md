# `*mut T`: `sub` and `byte_sub`

## `sub` for `*mut T`

```rust
#[must_use = "returns a new pointer rather than modifying its argument"]
pub const unsafe fn sub(self, count: usize) -> Self
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Stable since 1.26.0; const since 1.61.0.

Subtracts an unsigned offset from a pointer.

[Backward only: when to use `offset` instead of `sub`](sub-and-byte-sub-on-const-pointers.md#sub).

`count` is in units of T; e.g., a `count` of 3 represents a pointer
offset of `3 * size_of::<T>()` bytes.

### Safety

If any of the following conditions are violated, the result is Undefined Behavior:

* The offset in bytes, `count * size_of::<T>()`, computed on mathematical integers (without
  "wrapping around"), must fit in an `isize`.

* Let `result` be `self.addr() - count * size_of::<T>()`, computed on mathematical integers.
This must fit in a `usize`.

* [Bounds for a non-zero offset: one allocation holds the whole range from `result` to `self`](sub-and-byte-sub-on-const-pointers.md#safety).

[Largest allocation, and what follows for the conditions above](sub-and-byte-sub-on-const-pointers.md#safety).

Consider using [`wrapping_sub`](wrapping-sub-and-wrapping-byte-sub-on-const.md#wrapping_sub) instead if these constraints are
difficult to satisfy. The only advantage of this method is that it
enables more aggressive compiler optimizations.

### Examples

```rust
let s: &str = "123";

unsafe {
    let end: *const u8 = s.as_ptr().add(3);
    assert_eq!('3', *end.sub(1) as char);
    assert_eq!('2', *end.sub(2) as char);
}
```

## `byte_sub` for `*mut T`

```rust
#[must_use]
pub const unsafe fn byte_sub(self, count: usize) -> Self
```

`impl<T: PointeeSized> *mut T`. Stable since 1.75.0; const since 1.75.0.

Subtracts an unsigned offset in bytes from a pointer.

`count` is in units of bytes.

This is purely a convenience for casting to a `u8` pointer and
using [sub](sub-and-byte-sub-on-const-pointers.md#sub) on it. See that method for documentation
and safety requirements.

For non-`Sized` pointees this operation changes only the data pointer,
leaving the metadata untouched.

Source: [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs#L1016).
