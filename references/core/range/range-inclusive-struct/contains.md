# `std::range::RangeInclusive`: `contains`

```rust
pub fn contains<U>(&self, item: &U) -> bool
where
    Idx: PartialOrd<U>,
    U: ?Sized + PartialOrd<Idx>,
```

`impl<Idx: PartialOrd<Idx>> RangeInclusive<Idx>`. Stable since 1.95.0; const is nightly-only: `const_range`.

Returns `true` if `item` is contained in the range.

## Examples

```rust
use core::range::RangeInclusive;

assert!(!RangeInclusive::from(3..=5).contains(&2));
assert!( RangeInclusive::from(3..=5).contains(&3));
assert!( RangeInclusive::from(3..=5).contains(&4));
assert!( RangeInclusive::from(3..=5).contains(&5));
assert!(!RangeInclusive::from(3..=5).contains(&6));

assert!( RangeInclusive::from(3..=3).contains(&3));
assert!(!RangeInclusive::from(3..=2).contains(&3));

assert!( RangeInclusive::from(0.0..=1.0).contains(&1.0));
assert!(!RangeInclusive::from(0.0..=1.0).contains(&f32::NAN));
assert!(!RangeInclusive::from(0.0..=f32::NAN).contains(&0.0));
assert!(!RangeInclusive::from(f32::NAN..=1.0).contains(&1.0));
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/range.rs#L296).
