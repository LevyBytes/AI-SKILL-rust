# Traits implemented by `RangeToInclusive`, with `RangeBounds` for unsized types

## Every implemented trait

### Operator traits

```rust
impl<T> RangeBounds<T> for RangeToInclusive<T>
impl<T> IntoBounds<T> for RangeToInclusive<T>
impl<T> RangeBounds<T> for RangeToInclusive<&T>
impl<T> OneSidedRange<T> for RangeToInclusive<T> where Self: RangeBounds<T>
```

### Conversion traits

```rust
impl<T> From<RangeToInclusive<T>> for RangeToInclusive<T>
```

### Comparison, cloning, hashing and marker traits

```rust
impl<T> ClampBounds<T> for RangeToInclusive<T> where T: Ord
impl ClampBounds<f16> for RangeToInclusive<f16>
impl ClampBounds<f32> for RangeToInclusive<f32>
impl ClampBounds<f64> for RangeToInclusive<f64>
impl ClampBounds<f128> for RangeToInclusive<f128>
impl<Idx: Clone> Clone for RangeToInclusive<Idx>
impl<Idx: PartialEq> StructuralPartialEq for RangeToInclusive<Idx>
impl<Idx: PartialEq> PartialEq for RangeToInclusive<Idx>
impl<Idx: Eq> Eq for RangeToInclusive<Idx>
impl<Idx: Copy> Copy for RangeToInclusive<Idx>
impl<Idx: Hash> Hash for RangeToInclusive<Idx>
```

### Formatting and error traits

```rust
impl<Idx: Debug> Debug for RangeToInclusive<Idx>
```

### Other traits

```rust
impl SliceIndex<ByteStr> for RangeToInclusive<usize>
impl<T> SliceIndex<[T]> for RangeToInclusive<usize>
impl SliceIndex<str> for RangeToInclusive<usize>
```

## `RangeBounds<T>` for `RangeToInclusive<&T>`

```rust
impl<T> RangeBounds<T> for RangeToInclusive<&T>
```

Stable since 1.28.0; const is nightly-only: `const_range`.

If you need to use this implementation where `T` is unsized,
consider using the `RangeBounds` impl for a 2-tuple of [`Bound<&T>`](../bound-enum/bound-enum.md),
i.e. replace `..=end` with `(Bound::Unbounded, Bound::Included(end))`.

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L628).
