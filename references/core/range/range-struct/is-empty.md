# `std::range::Range`: `is_empty`

```rust
pub fn is_empty(&self) -> bool
where
    Idx: PartialOrd,
```

`impl<Idx: PartialOrd<Idx>> Range<Idx>`. Stable since 1.96.0; const is nightly-only: `const_range`.

Returns `true` if the range contains no items.

## Examples

```rust
use core::range::Range;

assert!(!Range::from(3..5).is_empty());
assert!( Range::from(3..3).is_empty());
assert!( Range::from(3..2).is_empty());
```

The range is empty if either side is incomparable:

```rust
use core::range::Range;

assert!(!Range::from(3.0..5.0).is_empty());
assert!( Range::from(3.0..f32::NAN).is_empty());
assert!( Range::from(f32::NAN..5.0).is_empty());
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/range.rs#L170).
