# `std::iter::zip` function and the `Zip` struct

## `zip`

```rust
pub fn zip<A, B>(a: A, b: B) -> Zip<A::IntoIter, B::IntoIter>
where
    A: IntoIterator,
    B: IntoIterator,
```

`std::iter::zip`, also `core::iter::zip`. Stable since 1.59.0.

Converts the arguments to iterators and zips them.

See the documentation of [`Iterator::zip`](../iterator-trait/adapting/zip.md) for more.

### Examples

```rust
use std::iter::zip;

let xs = [1, 2, 3];
let ys = [4, 5, 6];

let mut iter = zip(xs, ys);

assert_eq!(iter.next().unwrap(), (1, 4));
assert_eq!(iter.next().unwrap(), (2, 5));
assert_eq!(iter.next().unwrap(), (3, 6));
assert!(iter.next().is_none());

// Nested zips are also possible:
let zs = [7, 8, 9];

let mut iter = zip(zip(xs, ys), zs);

assert_eq!(iter.next().unwrap(), ((1, 4), 7));
assert_eq!(iter.next().unwrap(), ((2, 5), 8));
assert_eq!(iter.next().unwrap(), ((3, 6), 9));
assert!(iter.next().is_none());
```

## `Zip` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Zip<A, B> { /* private fields */ }
```

`std::iter::Zip`, also `core::iter::Zip`. Stable since 1.0.0.

An iterator that iterates two other iterators simultaneously.

This `struct` is created by [`zip`](#zip) or [`Iterator::zip`](../iterator-trait/adapting/zip.md).
See their documentation for more.

### Trait implementations

```rust
impl<A: Clone, B: Clone> Clone for Zip<A, B>
impl<A, B> Iterator for Zip<A, B> where A: Iterator, B: Iterator
impl<A, B> DoubleEndedIterator for Zip<A, B> where A: DoubleEndedIterator + ExactSizeIterator, B: DoubleEndedIterator + ExactSizeIterator
impl<A, B> ExactSizeIterator for Zip<A, B> where A: ExactSizeIterator, B: ExactSizeIterator
impl<A, B> FusedIterator for Zip<A, B> where A: FusedIterator, B: FusedIterator
impl<A, B> TrustedLen for Zip<A, B> where A: TrustedLen, B: TrustedLen
impl<A: Debug, B: Debug> Debug for Zip<A, B>
```

Source: [`zip.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/zip.rs#L65).
