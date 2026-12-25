# `IterMut`: `into_slice`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_slice(self) -> &'a mut [T]
```

`impl<'a, T> IterMut<'a, T>`. Stable since 1.4.0.

Views the underlying data as a subslice of the original data.

To avoid creating `&mut` references that alias, this is forced
to consume the iterator.

## Examples

Basic usage:

```rust
// First, we need a slice to call the `iter_mut` method on:
let mut slice = &mut [1, 2, 3];

// Then we call `iter_mut` on the slice to get the `IterMut` struct:
let mut iter = slice.iter_mut();
// Now, we call the `next` method to remove the first element of the iterator,
// unwrap and dereference what we get from `next` and increase its value by 1:
*iter.next().unwrap() += 1;
// Here the iterator does not contain the first element of the slice any more,
// so `into_slice` only returns the last two elements of the slice,
// and so this prints "[2, 3]":
println!("{:?}", iter.into_slice());
// The underlying slice still contains three elements, but its first element
// was increased by 1, so this prints "[2, 2, 3]":
println!("{:?}", slice);
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/iter.rs#L274).
