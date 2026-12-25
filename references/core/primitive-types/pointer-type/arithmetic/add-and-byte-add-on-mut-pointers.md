# `*mut T`: `add` and `byte_add`

## `add` for `*mut T`

```rust
#[must_use = "returns a new pointer rather than modifying its argument"]
pub const unsafe fn add(self, count: usize) -> Self
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Stable since 1.26.0; const since 1.61.0.

Adds an unsigned offset to a pointer.

[Forward only: when to use `offset` instead of `add`](add-and-byte-add-on-const-pointers.md#add).

`count` is in units of T; e.g., a `count` of 3 represents a pointer
offset of `3 * size_of::<T>()` bytes.

### Safety

If any of the following conditions are violated, the result is Undefined Behavior:

* The offset in bytes, `count * size_of::<T>()`, computed on mathematical integers (without
"wrapping around"), must fit in an `isize`.

* Let `result` be `self.addr() + count * size_of::<T>()`, computed on mathematical integers.
This must fit in a `usize`.

* [Bounds for a non-zero offset: one allocation holds the whole range from `self` to `result`](add-and-byte-add-on-const-pointers.md#safety).

[Largest allocation, and why `add` up to the length of a `Vec` is always safe](add-and-byte-add-on-const-pointers.md#safety).

Consider using [`wrapping_add`](wrapping-add-and-wrapping-byte-add-on-const.md#wrapping_add) instead if these constraints are
difficult to satisfy. The only advantage of this method is that it
enables more aggressive compiler optimizations.

### Examples

```rust
let mut s: String = "123".to_string();
let ptr: *mut u8 = s.as_mut_ptr();

unsafe {
    assert_eq!('2', *ptr.add(1) as char);
    assert_eq!('3', *ptr.add(2) as char);
}
```

## `byte_add` for `*mut T`

```rust
#[must_use]
pub const unsafe fn byte_add(self, count: usize) -> Self
```

`impl<T: PointeeSized> *mut T`. Stable since 1.75.0; const since 1.75.0.

Adds an unsigned offset in bytes to a pointer.

`count` is in units of bytes.

This is purely a convenience for casting to a `u8` pointer and
using [add](add-and-byte-add-on-const-pointers.md#add) on it. See that method for documentation
and safety requirements.

For non-`Sized` pointees this operation changes only the data pointer,
leaving the metadata untouched.

Source: [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs#L937).
