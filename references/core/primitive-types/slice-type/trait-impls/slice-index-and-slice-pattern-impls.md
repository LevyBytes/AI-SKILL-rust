# Traits implemented by `slice`: `SliceIndex`, `Write` and `SlicePattern`

```rust
impl<T> SliceIndex<[T]> for Clamp<usize>
impl<T> SliceIndex<[T]> for Clamp<Range<usize>>
impl<T> SliceIndex<[T]> for Clamp<RangeInclusive<usize>>
impl<T> SliceIndex<[T]> for Clamp<RangeFrom<usize>>
impl<T> SliceIndex<[T]> for Clamp<RangeTo<usize>>
impl<T> SliceIndex<[T]> for Clamp<RangeToInclusive<usize>>
impl<T> SliceIndex<[T]> for Clamp<RangeFull>
impl<T> SliceIndex<[T]> for Last
impl Write for &mut [u8]
impl<T> SliceIndex<[T]> for usize
impl<T> SliceIndex<[T]> for Range<usize>
impl<T> SliceIndex<[T]> for RangeTo<usize>
impl<T> SliceIndex<[T]> for RangeFrom<usize>
impl<T> SliceIndex<[T]> for RangeFull
impl<T> SliceIndex<[T]> for RangeInclusive<usize>
impl<T> SliceIndex<[T]> for RangeToInclusive<usize>
impl<T> SliceIndex<[T]> for (Bound<usize>, Bound<usize>)
impl<T> SlicePattern for [T]
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L916).
