# Traits implemented by `RangeFull`

## Operator traits

```rust
impl<T: ?Sized> RangeBounds<T> for RangeFull
impl<T> IntoBounds<T> for RangeFull
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T> ClampBounds<T> for RangeFull
impl Clone for RangeFull
impl Default for RangeFull
impl Eq for RangeFull
impl StructuralPartialEq for RangeFull
impl PartialEq for RangeFull
impl Copy for RangeFull
impl Hash for RangeFull
```

## Formatting and error traits

```rust
impl Debug for RangeFull
```

## Other traits

```rust
impl SliceIndex<ByteStr> for RangeFull
impl Distribution<bool> for RangeFull
impl Distribution<u8> for RangeFull
impl Distribution<i8> for RangeFull
impl Distribution<u16> for RangeFull
impl Distribution<i16> for RangeFull
impl Distribution<u32> for RangeFull
impl Distribution<i32> for RangeFull
impl Distribution<u64> for RangeFull
impl Distribution<i64> for RangeFull
impl Distribution<u128> for RangeFull
impl Distribution<i128> for RangeFull
impl Distribution<usize> for RangeFull
impl Distribution<isize> for RangeFull
impl<T> SliceIndex<[T]> for RangeFull
impl SliceIndex<str> for RangeFull
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L44).
