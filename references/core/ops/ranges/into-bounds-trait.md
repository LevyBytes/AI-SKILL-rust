# `std::ops::IntoBounds` trait

```rust
pub trait IntoBounds<T>: RangeBounds<T>
```

`std::ops::IntoBounds`, also `core::ops::IntoBounds`. Nightly-only: `range_into_bounds`; const is nightly-only: `const_range`.

Used to convert a range into start and end bounds, consuming the
range by value.

`IntoBounds` is implemented by Rust’s built-in range types, produced
by range syntax like `..`, `a..`, `..b`, `..=c`, `d..e`, or `f..=g`.

## `into_bounds`

```rust
fn into_bounds(self) -> (Bound<T>, Bound<T>)
```

Required. Nightly-only: `range_into_bounds`; const is nightly-only: `const_range`.

Convert this range into the start and end bounds.
Returns `(start_bound, end_bound)`.

### Examples

```rust
#![feature(range_into_bounds)]
use std::ops::Bound::*;
use std::ops::IntoBounds;

assert_eq!((0..5).into_bounds(), (Included(0), Excluded(5)));
assert_eq!((..=7).into_bounds(), (Unbounded, Included(7)));
```

## `intersect`

```rust
fn intersect<R>(self, other: R) -> (Bound<T>, Bound<T>)
where
    Self: Sized,
    T: Ord,
    R: Sized + IntoBounds<T>,
```

Provided. Nightly-only: `range_into_bounds`; const is nightly-only: `const_range`.

Compute the intersection of  `self` and `other`.

### Examples

```rust
#![feature(range_into_bounds)]
use std::ops::Bound::*;
use std::ops::IntoBounds;

assert_eq!((3..).intersect(..5), (Included(3), Excluded(5)));
assert_eq!((-12..387).intersect(0..256), (Included(0), Excluded(256)));
assert_eq!((1..5).intersect(..), (Included(1), Excluded(5)));
assert_eq!((1..=9).intersect(0..10), (Included(1), Included(9)));
assert_eq!((7..=13).intersect(8..13), (Included(8), Excluded(13)));
```

Combine with `is_empty` to determine if two ranges overlap.

```rust
#![feature(range_into_bounds)]
#![feature(range_bounds_is_empty)]
use std::ops::{RangeBounds, IntoBounds};

assert!(!(3..).intersect(..5).is_empty());
assert!(!(-12..387).intersect(0..256).is_empty());
assert!((1..5).intersect(6..).is_empty());
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L975).
