# `std::range::Range`: `iter`

```rust
pub fn iter(&self) -> RangeIter<Idx>
```

`impl<Idx: Step> Range<Idx>`. Stable since 1.96.0.

Creates an iterator over the elements within this range.

Shorthand for `.clone().into_iter()`

## Examples

```rust
use core::range::Range;

let mut i = Range::from(3..9).iter().map(|n| n*n);
assert_eq!(i.next(), Some(9));
assert_eq!(i.next(), Some(16));
assert_eq!(i.next(), Some(25));
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/range.rs#L108).
