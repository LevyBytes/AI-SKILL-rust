# `std::range::RangeFrom`: `iter`

```rust
pub fn iter(&self) -> RangeFromIter<Idx>
```

`impl<Idx: Step> RangeFrom<Idx>`. Stable since 1.96.0.

Creates an iterator over the elements within this range.

Shorthand for `.clone().into_iter()`

## Examples

```rust
use core::range::RangeFrom;

let mut i = RangeFrom::from(3..).iter().map(|n| n*n);
assert_eq!(i.next(), Some(9));
assert_eq!(i.next(), Some(16));
assert_eq!(i.next(), Some(25));
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/range.rs#L522).
