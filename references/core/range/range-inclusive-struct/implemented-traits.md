# Traits implemented by `std::range::RangeInclusive`, with `RangeBounds` for unsized types

## Traits implemented by `std::range::RangeInclusive`

### Operator traits

```rust
impl<T> RangeBounds<T> for RangeInclusive<T>
impl<T> RangeBounds<T> for RangeInclusive<&T>
impl<T> IntoBounds<T> for RangeInclusive<T>
```

### Conversion traits

```rust
impl<T> From<RangeInclusive<T>> for RangeInclusive<T>
```

### Comparison, cloning, hashing and marker traits

```rust
impl<Idx: Clone> Clone for RangeInclusive<Idx>
impl<Idx: Copy> Copy for RangeInclusive<Idx>
impl<Idx: PartialEq> StructuralPartialEq for RangeInclusive<Idx>
impl<Idx: PartialEq> PartialEq for RangeInclusive<Idx>
impl<Idx: Eq> Eq for RangeInclusive<Idx>
impl<Idx: Hash> Hash for RangeInclusive<Idx>
```

### Formatting and error traits

```rust
impl<Idx: Debug> Debug for RangeInclusive<Idx>
```

### Iterator traits

```rust
impl<A: Step> IntoIterator for RangeInclusive<A>
```

### Other traits

```rust
impl SliceIndex<ByteStr> for RangeInclusive<usize>
impl Distribution<u8> for RangeInclusive<u8>
impl Distribution<i8> for RangeInclusive<i8>
impl Distribution<u16> for RangeInclusive<u16>
impl Distribution<i16> for RangeInclusive<i16>
impl Distribution<u32> for RangeInclusive<u32>
impl Distribution<i32> for RangeInclusive<i32>
impl Distribution<u64> for RangeInclusive<u64>
impl Distribution<i64> for RangeInclusive<i64>
impl Distribution<u128> for RangeInclusive<u128>
impl Distribution<i128> for RangeInclusive<i128>
impl Distribution<usize> for RangeInclusive<usize>
impl Distribution<isize> for RangeInclusive<isize>
impl<T> SliceIndex<[T]> for RangeInclusive<usize>
impl GetDisjointMutIndex for RangeInclusive<usize>
impl SliceIndex<str> for RangeInclusive<usize>
```

## `RangeBounds<T>` for `RangeInclusive<&T>`

```rust
impl<T> RangeBounds<T> for RangeInclusive<&T>
```

Stable since 1.95.0; const is nightly-only: `const_range`.

If you need to use this implementation where `T` is unsized,
consider using the `RangeBounds` impl for a 2-tuple of [`Bound<&T>`](../../ops/ranges/bound-enum/bound-enum.md),
i.e. replace `start..=end` with `(Bound::Included(start), Bound::Included(end))`.

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/range.rs#L252).
