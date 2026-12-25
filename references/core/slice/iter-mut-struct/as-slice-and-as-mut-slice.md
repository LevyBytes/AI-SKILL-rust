# `IterMut`: `as_slice` and `as_mut_slice`

## `as_slice`

```rust
#[must_use]
pub fn as_slice(&self) -> &[T]
```

`impl<'a, T> IterMut<'a, T>`. Stable since 1.53.0.

Views the underlying data as a subslice of the original data.

### Examples

Basic usage:

```rust
// First, we need a slice to call the `iter_mut` method on:
let slice = &mut [1, 2, 3];

// Then we call `iter_mut` on the slice to get the `IterMut` iterator:
let mut iter = slice.iter_mut();
// Here `as_slice` still returns the whole slice, so this prints "[1, 2, 3]":
println!("{:?}", iter.as_slice());

// Now, we call the `next` method to remove the first element from the iterator
// and increment its value:
*iter.next().unwrap() += 1;
// Here the iterator does not contain the first element of the slice any more,
// so `as_slice` only returns the last two elements of the slice,
// and so this prints "[2, 3]":
println!("{:?}", iter.as_slice());

// The underlying slice still contains three elements, but its first element
// was increased by 1, so this prints "[2, 2, 3]":
println!("{:?}", slice);
```

## `as_mut_slice`

```rust
#[must_use]
pub fn as_mut_slice(&mut self) -> &mut [T]
```

`impl<'a, T> IterMut<'a, T>`. Nightly-only: `slice_iter_mut_as_mut_slice`.

Views the underlying data as a mutable subslice of the original data.

### Examples

Basic usage:

```rust
#![feature(slice_iter_mut_as_mut_slice)]

let mut slice: &mut [usize] = &mut [1, 2, 3];

// First, we get the iterator:
let mut iter = slice.iter_mut();
// Then, we get a mutable slice from it:
let mut_slice = iter.as_mut_slice();
// So if we check what the `as_mut_slice` method returned, we have "[1, 2, 3]":
assert_eq!(mut_slice, &mut [1, 2, 3]);

// We can use it to mutate the slice:
mut_slice[0] = 4;
mut_slice[2] = 5;

// Next, we can move to the second element of the slice, checking that
// it yields the value we just wrote:
assert_eq!(iter.next(), Some(&mut 4));
// Now `as_mut_slice` returns "[2, 5]":
assert_eq!(iter.as_mut_slice(), &mut [2, 5]);
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/iter.rs#L311).
