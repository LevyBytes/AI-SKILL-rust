# `slice`: `swap` and `swap_unchecked`

## `swap`

```rust
pub const fn swap(&mut self, a: usize, b: usize)
```

`impl<T> [T]`. Stable since 1.0.0; const since 1.85.0.

Swaps two elements in the slice.

If `a` equals to `b`, it's guaranteed that elements won't change value.

### Arguments

* a - The index of the first element
* b - The index of the second element

### Panics

Panics if `a` or `b` are out of bounds.

### Examples

```rust
let mut v = ["a", "b", "c", "d", "e"];
v.swap(2, 4);
assert!(v == ["a", "b", "e", "d", "c"]);
```

## `swap_unchecked`

```rust
pub const unsafe fn swap_unchecked(&mut self, a: usize, b: usize)
```

`impl<T> [T]`. Nightly-only: `slice_swap_unchecked`.

Swaps two elements in the slice, without doing bounds checking.

For a safe alternative see [`swap`](#swap).

### Arguments

* a - The index of the first element
* b - The index of the second element

### Safety

Calling this method with an out-of-bounds index is *[undefined behavior](../../../../language/unsafety/behavior-considered-undefined.md)*.
The caller has to ensure that `a < self.len()` and `b < self.len()`.

### Examples

```rust
#![feature(slice_swap_unchecked)]

let mut v = ["a", "b", "c", "d"];
// SAFETY: we know that 1 and 3 are both indices of the slice
unsafe { v.swap_unchecked(1, 3) };
assert!(v == ["a", "d", "c", "b"]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L910).
