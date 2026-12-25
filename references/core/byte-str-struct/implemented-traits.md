# Traits implemented by `ByteStr`

## Operator traits

```rust
impl<I> Index<I> for ByteStr where I: SliceIndex<ByteStr>
impl<I> IndexMut<I> for ByteStr where I: SliceIndex<ByteStr>
impl Deref for ByteStr
impl DerefMut for ByteStr
impl DerefPure for ByteStr
```

## Conversion traits

```rust
impl AsRef<[u8]> for ByteStr
impl AsRef<ByteStr> for ByteStr
impl AsRef<ByteStr> for str
impl AsMut<[u8]> for ByteStr
impl Borrow<[u8]> for ByteStr
impl BorrowMut<[u8]> for ByteStr
impl<'a> TryFrom<&'a ByteStr> for &'a str
impl<'a> TryFrom<&'a mut ByteStr> for &'a mut str
```

## Comparison, cloning, hashing and marker traits

```rust
impl CloneToUninit for ByteStr
impl Ord for ByteStr
impl PartialOrd for ByteStr
impl PartialEq for ByteStr
impl Eq for ByteStr
impl Hash for ByteStr
impl PartialEq<[u8]> for ByteStr
impl PartialEq<ByteStr> for [u8]
impl PartialEq<&[u8]> for ByteStr
impl PartialEq<ByteStr> for &[u8]
impl PartialEq<str> for ByteStr
impl PartialEq<ByteStr> for str
impl PartialEq<&str> for ByteStr
impl PartialEq<ByteStr> for &str
impl<const N: usize> PartialEq<[u8; N]> for ByteStr
impl<const N: usize> PartialEq<ByteStr> for [u8; N]
impl<const N: usize> PartialEq<&[u8; N]> for ByteStr
impl<const N: usize> PartialEq<ByteStr> for &[u8; N]
impl<'a> Default for &'a ByteStr
impl<'a> Default for &'a mut ByteStr
```

## Formatting and error traits

```rust
impl Debug for ByteStr
impl Display for ByteStr
```

## Other traits

```rust
impl SliceIndex<ByteStr> for RangeFull
impl SliceIndex<ByteStr> for usize
impl SliceIndex<ByteStr> for Range<usize>
impl SliceIndex<ByteStr> for RangeTo<usize>
impl SliceIndex<ByteStr> for RangeFrom<usize>
impl SliceIndex<ByteStr> for RangeInclusive<usize>
impl SliceIndex<ByteStr> for RangeToInclusive<usize>
impl SliceIndex<ByteStr> for (Bound<usize>, Bound<usize>)
```

Source: [`bstr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/bstr/mod.rs#L44).
