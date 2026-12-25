# `slice`: `clone_from_slice`

```rust
pub fn clone_from_slice(&mut self, src: &[T])
where
    T: Clone,
```

`impl<T> [T]`. Stable since 1.7.0; const is nightly-only: `const_clone`.

Copies the elements from `src` into `self`.

The length of `src` must be the same as `self`.

## Panics

This function will panic if the two slices have different lengths.

## Examples

Cloning two elements from a slice into another:

```rust
let src = [1, 2, 3, 4];
let mut dst = [0, 0];

// Because the slices have to be the same length,
// we slice the source slice from four elements
// to two. It will panic if we don't do this.
dst.clone_from_slice(&src[2..]);

assert_eq!(src, [1, 2, 3, 4]);
assert_eq!(dst, [3, 4]);
```

Rust enforces that there can only be one mutable reference with no
immutable references to a particular piece of data in a particular
scope. Because of this, attempting to use `clone_from_slice` on a
single slice will result in a compile failure:

```rust,compile_fail
let mut slice = [1, 2, 3, 4, 5];

slice[..2].clone_from_slice(&slice[3..]); // compile fail!
```

To work around this, we can use [`split_at_mut`](../splitting/split-at-and-split-at-mut.md#split_at_mut) to create two distinct
sub-slices from a slice:

```rust
let mut slice = [1, 2, 3, 4, 5];

{
    let (left, right) = slice.split_at_mut(2);
    left.clone_from_slice(&right[1..]);
}

assert_eq!(slice, [4, 5, 3, 4, 5]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L4271).
