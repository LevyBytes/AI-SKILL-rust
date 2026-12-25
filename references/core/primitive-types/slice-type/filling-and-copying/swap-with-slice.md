# `slice`: `swap_with_slice`

```rust
pub fn swap_with_slice(&mut self, other: &mut [T])
```

`impl<T> [T]`. Stable since 1.27.0; const is nightly-only: `const_swap_with_slice`.

Swaps all elements in `self` with those in `other`.

The length of `other` must be the same as `self`.

## Panics

This function will panic if the two slices have different lengths.

## Example

Swapping two elements across slices:

```rust
let mut slice1 = [0, 0];
let mut slice2 = [1, 2, 3, 4];

slice1.swap_with_slice(&mut slice2[2..]);

assert_eq!(slice1, [3, 4]);
assert_eq!(slice2, [1, 2, 0, 0]);
```

Rust enforces that there can only be one mutable reference to a
particular piece of data in a particular scope. Because of this,
attempting to use `swap_with_slice` on a single slice will result in
a compile failure:

```rust,compile_fail
let mut slice = [1, 2, 3, 4, 5];
slice[..2].swap_with_slice(&mut slice[3..]); // compile fail!
```

To work around this, we can use [`split_at_mut`](../splitting/split-at-and-split-at-mut.md#split_at_mut) to create two distinct
mutable sub-slices from a slice:

```rust
let mut slice = [1, 2, 3, 4, 5];

{
    let (left, right) = slice.split_at_mut(2);
    left.swap_with_slice(&mut right[1..]);
}

assert_eq!(slice, [4, 5, 3, 1, 2]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L4440).
