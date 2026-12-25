# `std::range::RangeInclusive`: `iter`

```rust
pub fn iter(&self) -> RangeInclusiveIter<Idx>
```

`impl<Idx: Step> RangeInclusive<Idx>`. Stable since 1.95.0.

Creates an iterator over the elements within this range.

Shorthand for `.clone().into_iter()`

## Examples

```rust
use core::range::RangeInclusive;

let mut i = RangeInclusive::from(3..=8).iter().map(|n| n*n);
assert_eq!(i.next(), Some(9));
assert_eq!(i.next(), Some(16));
assert_eq!(i.next(), Some(25));
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/range.rs#L354).
