# `std::range::RangeIter` struct

```rust
pub struct RangeIter<A>(/* private fields */);
```

`std::range::RangeIter`, also `core::range::RangeIter`. Stable since 1.96.0.

By-value [`Range`](range-struct/range-struct.md) iterator.

## `remainder`

```rust
pub fn remainder(self) -> Range<A>
```

`impl<A> RangeIter<A>`. Nightly-only: `new_range_remainder`.

Returns the remainder of the range being iterated over.

### Examples

```rust
#![feature(new_range_remainder)]

let range = core::range::Range::from(3..11);
let mut iter = range.into_iter();
assert_eq!(iter.clone().remainder(), range);
iter.next();
assert_eq!(iter.clone().remainder(), core::range::Range::from(4..11));
iter.by_ref().for_each(drop);
assert!(iter.remainder().is_empty());
```

## Trait implementations

```rust
impl<A: Debug> Debug for RangeIter<A>
impl<A: Clone> Clone for RangeIter<A>
impl<A: Step> Iterator for RangeIter<A>
impl<A: Step> DoubleEndedIterator for RangeIter<A>
impl<A: TrustedStep> TrustedLen for RangeIter<A>
impl<A: Step> FusedIterator for RangeIter<A>
impl ExactSizeIterator for RangeIter<usize>
impl ExactSizeIterator for RangeIter<u8>
impl ExactSizeIterator for RangeIter<u16>
impl ExactSizeIterator for RangeIter<isize>
impl ExactSizeIterator for RangeIter<i8>
impl ExactSizeIterator for RangeIter<i16>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/range/iter.rs#L11).
