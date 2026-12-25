# `NonNull`: `add` and `byte_add`

## `add`

```rust
#[must_use = "returns a new pointer rather than modifying its argument"]
pub const unsafe fn add(self, count: usize) -> Self
where
    T: Sized,
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0; const since 1.80.0.

Adds an unsigned offset to a pointer.

[Forward only: when to use `offset` instead of `add`](../../primitive-types/pointer-type/arithmetic/add-and-byte-add-on-const-pointers.md#add); [`offset`](offset-and-byte-offset.md#offset).

`count` is in units of T; e.g., a `count` of 3 represents a pointer
offset of `3 * size_of::<T>()` bytes.

### Safety

If any of the following conditions are violated, the result is Undefined Behavior:

* The offset in bytes, `count * size_of::<T>()`, computed on mathematical integers (without
"wrapping around"), must fit in an `isize`.

* Let `result` be `self.addr() + count * size_of::<T>()`, computed on mathematical integers.
This must fit in a `usize`.

* [Bounds for a non-zero offset: one allocation holds the whole range from `self` to `result`](../../primitive-types/pointer-type/arithmetic/add-and-byte-add-on-const-pointers.md#safety).

[Largest allocation, and why `add` up to the length of a `Vec` is always safe](../../primitive-types/pointer-type/arithmetic/add-and-byte-add-on-const-pointers.md#safety).

### Examples

```rust
use std::ptr::NonNull;

let s: &str = "123";
let ptr: NonNull<u8> = NonNull::new(s.as_ptr().cast_mut()).unwrap();

unsafe {
    println!("{}", ptr.add(1).read() as char);
    println!("{}", ptr.add(2).read() as char);
}
```

## `byte_add`

```rust
#[must_use]
pub const unsafe fn byte_add(self, count: usize) -> Self
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0; const since 1.80.0.

Calculates the offset from a pointer in bytes (convenience for `.byte_offset(count as isize)`).

`count` is in units of bytes.

This is purely a convenience for casting to a `u8` pointer and
using [`add`](#add) on it. See that method for documentation
and safety requirements.

For non-`Sized` pointees this operation changes only the data pointer,
leaving the metadata untouched.

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L619).
