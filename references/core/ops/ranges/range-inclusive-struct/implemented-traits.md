# Traits implemented by `RangeInclusive`, with `RangeBounds` for unsized types

## Traits implemented by `std::ops::RangeInclusive`

### Operator traits

```rust
impl<T> RangeBounds<T> for RangeInclusive<T>
impl<T> IntoBounds<T> for RangeInclusive<T>
impl<T> RangeBounds<T> for RangeInclusive<&T>
```

### Conversion traits

```rust
impl<T> From<RangeInclusive<T>> for RangeInclusive<T>
```

### Comparison, cloning, hashing and marker traits

```rust
impl<T> ClampBounds<T> for RangeInclusive<T> where T: Ord
impl ClampBounds<f16> for RangeInclusive<f16>
impl ClampBounds<f32> for RangeInclusive<f32>
impl ClampBounds<f64> for RangeInclusive<f64>
impl ClampBounds<f128> for RangeInclusive<f128>
impl<Idx: Eq> Eq for RangeInclusive<Idx>
impl<Idx: PartialEq> StructuralPartialEq for RangeInclusive<Idx>
impl<Idx: PartialEq> PartialEq for RangeInclusive<Idx>
impl<Idx: Clone> Clone for RangeInclusive<Idx>
impl<Idx: Hash> Hash for RangeInclusive<Idx>
```

### Formatting and error traits

```rust
impl<Idx: Debug> Debug for RangeInclusive<Idx>
```

### Iterator traits

```rust
impl ExactSizeIterator for RangeInclusive<u8>
impl ExactSizeIterator for RangeInclusive<i8>
impl ExactSizeIterator for RangeInclusive<NonZero<u8>>
impl ExactSizeIterator for RangeInclusive<NonZero<u16>>
impl ExactSizeIterator for RangeInclusive<NonZero<usize>>
impl ExactSizeIterator for RangeInclusive<u16>
impl ExactSizeIterator for RangeInclusive<i16>
impl<A: Step> Iterator for RangeInclusive<A>
impl<A: Step> DoubleEndedIterator for RangeInclusive<A>
impl<A: TrustedStep> TrustedLen for RangeInclusive<A>
impl<A: Step> FusedIterator for RangeInclusive<A>
```

### Other traits

```rust
impl SliceIndex<ByteStr> for RangeInclusive<usize>
impl<T> SliceIndex<[T]> for RangeInclusive<usize>
impl GetDisjointMutIndex for RangeInclusive<usize>
impl SliceIndex<str> for RangeInclusive<usize>
```

## `RangeBounds<T>` for `RangeInclusive<&T>`

```rust
impl<T> RangeBounds<T> for RangeInclusive<&T>
```

Stable since 1.28.0; const is nightly-only: `const_range`.

If you need to use this implementation where `T` is unsized,
consider using the `RangeBounds` impl for a 2-tuple of [`Bound<&T>`](../bound-enum/bound-enum.md),
i.e. replace `start..=end` with `(Bound::Included(start), Bound::Included(end))`.

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L362).
