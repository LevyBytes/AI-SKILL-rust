# `Iterator`: `cmp` and `cmp_by`

## `cmp`

```rust
fn cmp<I>(self, other: I) -> Ordering
where
    I: IntoIterator<Item = Self::Item>,
    Self::Item: Ord,
    Self: Sized,
```

Provided. Stable since 1.5.0.

[Lexicographically](../../../cmp/ord-trait/lexicographical-comparison.md#lexicographical-comparison) compares the elements of this [`Iterator`](../iterator-trait-and-item.md) with those
of another.

### Examples

```rust
use std::cmp::Ordering;

assert_eq!([1].iter().cmp([1].iter()), Ordering::Equal);
assert_eq!([1].iter().cmp([1, 2].iter()), Ordering::Less);
assert_eq!([1, 2].iter().cmp([1].iter()), Ordering::Greater);
```

## `cmp_by`

```rust
fn cmp_by<I, F>(self, other: I, cmp: F) -> Ordering
where
    Self: Sized,
    I: IntoIterator,
    F: FnMut(Self::Item, I::Item) -> Ordering,
```

Provided. Nightly-only: `iter_order_by`.

[Lexicographically](../../../cmp/ord-trait/lexicographical-comparison.md#lexicographical-comparison) compares the elements of this [`Iterator`](../iterator-trait-and-item.md) with those
of another with respect to the specified comparison function.

### Examples

```rust
#![feature(iter_order_by)]

use std::cmp::Ordering;

let xs = [1, 2, 3, 4];
let ys = [1, 4, 9, 16];

assert_eq!(xs.into_iter().cmp_by(ys, |x, y| x.cmp(&y)), Ordering::Less);
assert_eq!(xs.into_iter().cmp_by(ys, |x, y| (x * x).cmp(&y)), Ordering::Equal);
assert_eq!(xs.into_iter().cmp_by(ys, |x, y| (2 * x).cmp(&y)), Ordering::Greater);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L3729).
