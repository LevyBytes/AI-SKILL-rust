# Traits implemented by `std::range::RangeFrom`, with `RangeBounds` for unsized types

## Every implemented trait

### Operator traits

```rust
impl Index<RangeFrom<usize>> for CStr
impl<T> RangeBounds<T> for RangeFrom<T>
impl<T> RangeBounds<T> for RangeFrom<&T>
impl<T> IntoBounds<T> for RangeFrom<T>
impl<T> OneSidedRange<T> for RangeFrom<T> where Self: RangeBounds<T>
```

### Conversion traits

```rust
impl<T> From<RangeFrom<T>> for RangeFrom<T>
```

### Comparison, cloning, hashing and marker traits

```rust
impl<Idx: Clone> Clone for RangeFrom<Idx>
impl<Idx: PartialEq> StructuralPartialEq for RangeFrom<Idx>
impl<Idx: PartialEq> PartialEq for RangeFrom<Idx>
impl<Idx: Eq> Eq for RangeFrom<Idx>
impl<Idx: Copy> Copy for RangeFrom<Idx>
impl<Idx: Hash> Hash for RangeFrom<Idx>
```

### Formatting and error traits

```rust
impl<Idx: Debug> Debug for RangeFrom<Idx>
```

### Iterator traits

```rust
impl<A: Step> IntoIterator for RangeFrom<A>
```

### Other traits

```rust
impl SliceIndex<ByteStr> for RangeFrom<usize>
impl<T> SliceIndex<[T]> for RangeFrom<usize>
impl SliceIndex<str> for RangeFrom<usize>
```

## `RangeBounds<T>` for `RangeFrom<&T>`

```rust
impl<T> RangeBounds<T> for RangeFrom<&T>
```

Stable since 1.96.0; const is nightly-only: `const_range`.

If you need to use this implementation where `T` is unsized,
consider using the `RangeBounds` impl for a 2-tuple of [`Bound<&T>`](../../ops/ranges/bound-enum/bound-enum.md),
i.e. replace `start..` with `(Bound::Included(start), Bound::Unbounded)`.

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/range.rs#L490).
