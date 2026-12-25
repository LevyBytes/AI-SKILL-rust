# `RangeBounds`: `is_empty`

```rust
fn is_empty(&self) -> bool
where
    T: PartialOrd,
```

Provided. Nightly-only: `range_bounds_is_empty`; const is nightly-only: `const_range`.

Returns `true` if the range contains no items.
One-sided ranges (`RangeFrom`, etc) always return `false`.

## Examples

```rust
#![feature(range_bounds_is_empty)]
use std::ops::RangeBounds;

assert!(!(3..).is_empty());
assert!(!(..2).is_empty());
assert!(!RangeBounds::is_empty(&(3..5)));
assert!( RangeBounds::is_empty(&(3..3)));
assert!( RangeBounds::is_empty(&(3..2)));
```

The range is empty if either side is incomparable:

```rust
#![feature(range_bounds_is_empty)]
use std::ops::RangeBounds;

assert!(!RangeBounds::is_empty(&(3.0..5.0)));
assert!( RangeBounds::is_empty(&(3.0..f32::NAN)));
assert!( RangeBounds::is_empty(&(f32::NAN..5.0)));
```

But never empty if either side is unbounded:

```rust
#![feature(range_bounds_is_empty)]
use std::ops::RangeBounds;

assert!(!(..0).is_empty());
assert!(!(i32::MAX..).is_empty());
assert!(!RangeBounds::<u8>::is_empty(&(..)));
```

`(Excluded(a), Excluded(b))` is only empty if `a >= b`:

```rust
#![feature(range_bounds_is_empty)]
use std::ops::Bound::*;
use std::ops::RangeBounds;

assert!(!(Excluded(1), Excluded(3)).is_empty());
assert!(!(Excluded(1), Excluded(2)).is_empty());
assert!( (Excluded(1), Excluded(1)).is_empty());
assert!( (Excluded(2), Excluded(1)).is_empty());
assert!( (Excluded(3), Excluded(1)).is_empty());
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L954).
