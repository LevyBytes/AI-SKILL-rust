# `slice`: `copy_within`

```rust
pub fn copy_within<R: RangeBounds<usize>>(&mut self, src: R, dest: usize)
where
    T: Copy,
```

`impl<T> [T]`. Stable since 1.37.0.

Copies elements from one part of the slice to another part of itself,
using a memmove.

`src` is the range within `self` to copy from. `dest` is the starting
index of the range within `self` to copy to, which will have the same
length as `src`. The two ranges may overlap. The ends of the two ranges
must be less than or equal to `self.len()`.

## Panics

This function will panic if either range exceeds the end of the slice,
or if the end of `src` is before the start.

## Examples

Copying four bytes within a slice:

```rust
let mut bytes = *b"Hello, World!";

bytes.copy_within(1..5, 8);

assert_eq!(&bytes, b"Hello, Wello!");
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L4372).
