# `RangeTo`: `contains` and its `RangeBounds` implementation

## `contains`

```rust
pub fn contains<U>(&self, item: &U) -> bool
where
    Idx: PartialOrd<U>,
    U: ?Sized + PartialOrd<Idx>,
```

`impl<Idx: PartialOrd<Idx>> RangeTo<Idx>`. Stable since 1.35.0; const is nightly-only: `const_range`.

Returns `true` if `item` is contained in the range.

### Examples

```rust
assert!( (..5).contains(&-1_000_000_000));
assert!( (..5).contains(&4));
assert!(!(..5).contains(&5));

assert!( (..1.0).contains(&0.5));
assert!(!(..1.0).contains(&f32::NAN));
assert!(!(..f32::NAN).contains(&0.5));
```

## `RangeBounds<T>` for `RangeTo<&T>`

```rust
impl<T> RangeBounds<T> for RangeTo<&T>
```

Stable since 1.28.0; const is nightly-only: `const_range`.

If you need to use this implementation where `T` is unsized,
consider using the `RangeBounds` impl for a 2-tuple of [`Bound<&T>`](../bound-enum/bound-enum.md),
i.e. replace `..end` with `(Bound::Unbounded, Bound::Excluded(end))`.

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L318).
