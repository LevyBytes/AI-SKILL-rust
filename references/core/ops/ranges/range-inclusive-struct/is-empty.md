# `RangeInclusive`: `is_empty`

```rust
pub fn is_empty(&self) -> bool
where
    Idx: PartialOrd,
```

`impl<Idx: PartialOrd<Idx>> RangeInclusive<Idx>`. Stable since 1.47.0; const is nightly-only: `const_range`.

Returns `true` if the range contains no items.

## Examples

```rust
assert!(!(3..=5).is_empty());
assert!(!(3..=3).is_empty());
assert!( (3..=2).is_empty());
```

The range is empty if either side is incomparable:

```rust
assert!(!(3.0..=5.0).is_empty());
assert!( (3.0..=f32::NAN).is_empty());
assert!( (f32::NAN..=5.0).is_empty());
```

This method returns `true` after iteration has finished:

```rust
let mut r = 3..=5;
for _ in r.by_ref() {}
// Precise field values are unspecified here
assert!(r.is_empty());
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L577).
