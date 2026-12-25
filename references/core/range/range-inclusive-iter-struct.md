# `std::range::RangeInclusiveIter` struct

```rust
pub struct RangeInclusiveIter<A>(/* private fields */);
```

`std::range::RangeInclusiveIter`, also `core::range::RangeInclusiveIter`. Stable since 1.95.0.

By-value [`RangeInclusive`](range-inclusive-struct/range-inclusive-struct.md) iterator.

## `remainder`

```rust
pub fn remainder(self) -> Option<RangeInclusive<A>>
```

`impl<A: Step> RangeInclusiveIter<A>`. Nightly-only: `new_range_remainder`.

Returns the remainder of the range being iterated over.

If the iterator is exhausted or empty, returns `None`.

### Examples

```rust
#![feature(new_range_remainder)]

let range = core::range::RangeInclusive::from(3..=11);
let mut iter = range.into_iter();
assert_eq!(iter.clone().remainder().unwrap(), range);
iter.next();
assert_eq!(iter.clone().remainder().unwrap(), core::range::RangeInclusive::from(4..=11));
iter.by_ref().for_each(drop);
assert!(iter.remainder().is_none());
```

## Trait implementations

```rust
impl<A: Debug> Debug for RangeInclusiveIter<A>
impl<A: Clone> Clone for RangeInclusiveIter<A>
impl<A: Step> Iterator for RangeInclusiveIter<A>
impl<A: Step> DoubleEndedIterator for RangeInclusiveIter<A>
impl<A: TrustedStep> TrustedLen for RangeInclusiveIter<A>
impl<A: Step> FusedIterator for RangeInclusiveIter<A>
impl ExactSizeIterator for RangeInclusiveIter<u8>
impl ExactSizeIterator for RangeInclusiveIter<i8>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/range/iter.rs#L172).
