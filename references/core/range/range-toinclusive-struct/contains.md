# `std::range::RangeToInclusive`: `contains`

```rust
pub fn contains<U>(&self, item: &U) -> bool
where
    Idx: PartialOrd<U>,
    U: ?Sized + PartialOrd<Idx>,
```

`impl<Idx: PartialOrd<Idx>> RangeToInclusive<Idx>`. Stable since 1.96.0; const is nightly-only: `const_range`.

Returns `true` if `item` is contained in the range.

## Examples

```rust
assert!( (..=5).contains(&-1_000_000_000));
assert!( (..=5).contains(&5));
assert!(!(..=5).contains(&6));

assert!( (..=1.0).contains(&1.0));
assert!(!(..=1.0).contains(&f32::NAN));
assert!(!(..=f32::NAN).contains(&0.5));
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/range.rs#L697).
