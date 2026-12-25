# `std::ptr::swap_nonoverlapping` function

```rust
pub const unsafe fn swap_nonoverlapping<T>(x: *mut T, y: *mut T, count: usize)
```

`std::ptr::swap_nonoverlapping`, also `core::ptr::swap_nonoverlapping`. Stable since 1.27.0; const since 1.88.0.

Swaps `count * size_of::<T>()` bytes between the two regions of memory
beginning at `x` and `y`. The two regions must *not* overlap.

The operation is "untyped" in the sense that data may be uninitialized or otherwise violate the
requirements of `T`. The initialization state is preserved exactly.

## Safety

Behavior is undefined if any of the following conditions are violated:

* Both `x` and `y` must be [valid](ptr-module-validity-and-alignment.md#safety) for both reads and writes of `count * size_of::<T>()` bytes.

* Both `x` and `y` must be properly aligned.

* The region of memory beginning at `x` with a size of `count * size_of::<T>()` bytes must *not* overlap with the region of memory
  beginning at `y` with the same size.

Note that even if the effectively copied size (`count * size_of::<T>()`) is `0`,
the pointers must be properly aligned.

## Examples

Basic usage:

```rust
use std::ptr;

let mut x = [1, 2, 3, 4];
let mut y = [7, 8, 9];

unsafe {
    ptr::swap_nonoverlapping(x.as_mut_ptr(), y.as_mut_ptr(), 2);
}

assert_eq!(x, [7, 8, 3, 4]);
assert_eq!(y, [1, 2, 9]);
```

Source: [`ptr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mod.rs#L1403).
