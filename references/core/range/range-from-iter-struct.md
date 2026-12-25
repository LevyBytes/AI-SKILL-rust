# `std::range::RangeFromIter` struct

```rust
pub struct RangeFromIter<A> { /* private fields */ }
```

`std::range::RangeFromIter`, also `core::range::RangeFromIter`. Stable since 1.96.0.

By-value [`RangeFrom`](range-from-struct/range-from-struct.md) iterator.

## `remainder`

```rust
pub fn remainder(self) -> RangeFrom<A>
```

`impl<A: Step> RangeFromIter<A>`. Nightly-only: `new_range_remainder`.

Returns the remainder of the range being iterated over.

### Examples

```rust
#![feature(new_range_remainder)]

let range = core::range::RangeFrom::from(3..);
let mut iter = range.into_iter();
assert_eq!(iter.clone().remainder(), range);
iter.next();
assert_eq!(iter.remainder(), core::range::RangeFrom::from(4..));
```

## Trait implementations

```rust
impl<A: Debug> Debug for RangeFromIter<A>
impl<A: Clone> Clone for RangeFromIter<A>
impl<A: Step> Iterator for RangeFromIter<A>
impl<A: TrustedStep> TrustedLen for RangeFromIter<A>
impl<A: Step> FusedIterator for RangeFromIter<A>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/range/iter.rs#L327).
