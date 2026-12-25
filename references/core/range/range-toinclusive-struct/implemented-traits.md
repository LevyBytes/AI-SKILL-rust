# Traits implemented by `std::range::RangeToInclusive`

## Operator traits

```rust
impl<T> RangeBounds<T> for RangeToInclusive<T>
impl<T> RangeBounds<T> for RangeToInclusive<&T>
impl<T> IntoBounds<T> for RangeToInclusive<T>
impl<T> OneSidedRange<T> for RangeToInclusive<T> where Self: RangeBounds<T>
```

## Conversion traits

```rust
impl<T> From<RangeToInclusive<T>> for RangeToInclusive<T>
```

## Comparison, cloning, hashing and marker traits

```rust
impl<Idx: Copy> Copy for RangeToInclusive<Idx>
impl<Idx: Clone> Clone for RangeToInclusive<Idx>
impl<Idx: PartialEq> StructuralPartialEq for RangeToInclusive<Idx>
impl<Idx: PartialEq> PartialEq for RangeToInclusive<Idx>
impl<Idx: Eq> Eq for RangeToInclusive<Idx>
impl<Idx: Hash> Hash for RangeToInclusive<Idx>
```

## Formatting and error traits

```rust
impl<Idx: Debug> Debug for RangeToInclusive<Idx>
```

## Other traits

```rust
impl SliceIndex<ByteStr> for RangeToInclusive<usize>
impl<T> SliceIndex<[T]> for RangeToInclusive<usize>
impl SliceIndex<str> for RangeToInclusive<usize>
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/range.rs#L665).
