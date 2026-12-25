# `Iterator`: `partial_cmp` and `partial_cmp_by`

## `partial_cmp`

```rust
fn partial_cmp<I>(self, other: I) -> Option<Ordering>
where
    I: IntoIterator,
    Self::Item: PartialOrd<I::Item>,
    Self: Sized,
```

Provided. Stable since 1.5.0.

[Lexicographically](../../../cmp/ord-trait/lexicographical-comparison.md#lexicographical-comparison) compares the [`PartialOrd`](../../../cmp/partial-ord-trait/partial-ord-trait-and-corollaries.md) elements of
this [`Iterator`](../iterator-trait-and-item.md) with those of another. The comparison works like short-circuit
evaluation, returning a result without comparing the remaining elements.
As soon as an order can be determined, the evaluation stops and a result is returned.

### Examples

```rust
use std::cmp::Ordering;

assert_eq!([1.].iter().partial_cmp([1.].iter()), Some(Ordering::Equal));
assert_eq!([1.].iter().partial_cmp([1., 2.].iter()), Some(Ordering::Less));
assert_eq!([1., 2.].iter().partial_cmp([1.].iter()), Some(Ordering::Greater));
```

For floating-point numbers, NaN does not have a total order and will result
in `None` when compared:

```rust
assert_eq!([f64::NAN].iter().partial_cmp([1.].iter()), None);
```

The results are determined by the order of evaluation.

```rust
use std::cmp::Ordering;

assert_eq!([1.0, f64::NAN].iter().partial_cmp([2.0, f64::NAN].iter()), Some(Ordering::Less));
assert_eq!([2.0, f64::NAN].iter().partial_cmp([1.0, f64::NAN].iter()), Some(Ordering::Greater));
assert_eq!([f64::NAN, 1.0].iter().partial_cmp([f64::NAN, 2.0].iter()), None);
```

## `partial_cmp_by`

```rust
fn partial_cmp_by<I, F>(self, other: I, partial_cmp: F) -> Option<Ordering>
where
    Self: Sized,
    I: IntoIterator,
    F: FnMut(Self::Item, I::Item) -> Option<Ordering>,
```

Provided. Nightly-only: `iter_order_by`.

[Lexicographically](../../../cmp/ord-trait/lexicographical-comparison.md#lexicographical-comparison) compares the elements of this [`Iterator`](../iterator-trait-and-item.md) with those
of another with respect to the specified comparison function.

### Examples

```rust
#![feature(iter_order_by)]

use std::cmp::Ordering;

let xs = [1.0, 2.0, 3.0, 4.0];
let ys = [1.0, 4.0, 9.0, 16.0];

assert_eq!(
    xs.iter().partial_cmp_by(ys, |x, y| x.partial_cmp(&y)),
    Some(Ordering::Less)
);
assert_eq!(
    xs.iter().partial_cmp_by(ys, |x, y| (x * x).partial_cmp(&y)),
    Some(Ordering::Equal)
);
assert_eq!(
    xs.iter().partial_cmp_by(ys, |x, y| (2.0 * x).partial_cmp(&y)),
    Some(Ordering::Greater)
);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L3814).
