# Traits implemented by `Range`, with `RangeBounds` for unsized types

## Traits implemented by `std::ops::Range`

### Operator traits

```rust
impl<T> RangeBounds<T> for Range<T>
impl<T> IntoBounds<T> for Range<T>
impl<T> RangeBounds<T> for Range<&T>
```

### Conversion traits

```rust
impl<T> From<Range<T>> for Range<T>
```

### Comparison, cloning, hashing and marker traits

```rust
impl<Idx: Clone> Clone for Range<Idx>
impl<Idx: Default> Default for Range<Idx>
impl<Idx: PartialEq> StructuralPartialEq for Range<Idx>
impl<Idx: PartialEq> PartialEq for Range<Idx>
impl<Idx: Eq> Eq for Range<Idx>
impl<Idx: Hash> Hash for Range<Idx>
```

### Formatting and error traits

```rust
impl<Idx: Debug> Debug for Range<Idx>
```

### Iterator traits

```rust
impl<A: Step> Iterator for Range<A>
impl ExactSizeIterator for Range<usize>
impl ExactSizeIterator for Range<u8>
impl ExactSizeIterator for Range<u16>
impl ExactSizeIterator for Range<isize>
impl ExactSizeIterator for Range<i8>
impl ExactSizeIterator for Range<i16>
impl ExactSizeIterator for Range<NonZero<usize>>
impl ExactSizeIterator for Range<NonZero<u8>>
impl ExactSizeIterator for Range<NonZero<u16>>
impl ExactSizeIterator for Range<u32>
impl ExactSizeIterator for Range<i32>
impl<A: Step> DoubleEndedIterator for Range<A>
impl<A: TrustedStep> TrustedLen for Range<A>
impl<A: Step> FusedIterator for Range<A>
```

### Other traits

```rust
impl SliceIndex<ByteStr> for Range<usize>
impl<T: CloneFromCell> CloneFromCell for Range<T>
impl<T> SliceIndex<[T]> for Range<usize>
impl GetDisjointMutIndex for Range<usize>
impl SliceIndex<str> for Range<usize>
```

## `RangeBounds<T>` for `Range<&T>`

```rust
impl<T> RangeBounds<T> for Range<&T>
```

Stable since 1.28.0; const is nightly-only: `const_range`.

If you need to use this implementation where `T` is unsized,
consider using the `RangeBounds` impl for a 2-tuple of [`Bound<&T>`](../bound-enum/bound-enum.md),
i.e. replace `start..end` with `(Bound::Included(start), Bound::Excluded(end))`.

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L86).
