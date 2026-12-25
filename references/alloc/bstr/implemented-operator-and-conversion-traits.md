# Traits implemented by `ByteString`: operators, conversions, comparison and markers

## Operator traits

```rust
impl Deref for ByteString
impl DerefMut for ByteString
impl DerefPure for ByteString
impl Index<usize> for ByteString
impl Index<RangeFull> for ByteString
impl Index<Range<usize>> for ByteString
impl Index<RangeInclusive<usize>> for ByteString
impl Index<RangeFrom<usize>> for ByteString
impl Index<RangeTo<usize>> for ByteString
impl Index<RangeToInclusive<usize>> for ByteString
impl IndexMut<usize> for ByteString
impl IndexMut<RangeFull> for ByteString
impl IndexMut<Range<usize>> for ByteString
impl IndexMut<RangeInclusive<usize>> for ByteString
impl IndexMut<RangeFrom<usize>> for ByteString
impl IndexMut<RangeTo<usize>> for ByteString
impl IndexMut<RangeToInclusive<usize>> for ByteString
```

## Conversion traits

```rust
impl AsRef<[u8]> for ByteString
impl AsRef<ByteStr> for ByteString
impl AsMut<[u8]> for ByteString
impl AsMut<ByteStr> for ByteString
impl Borrow<[u8]> for ByteString
impl Borrow<ByteStr> for ByteString
impl BorrowMut<[u8]> for ByteString
impl BorrowMut<ByteStr> for ByteString
impl From<ByteString> for Vec<u8>
impl<'a> From<&'a ByteStr> for ByteString
impl<'a> From<ByteString> for Cow<'a, ByteStr>
impl<'a> From<&'a ByteString> for Cow<'a, ByteStr>
impl FromStr for ByteString
impl TryFrom<ByteString> for String
impl<'a> TryFrom<&'a ByteString> for &'a str
```

## Comparison, cloning, hashing and marker traits

```rust
impl Clone for ByteString
impl Default for ByteString
impl Hash for ByteString
impl Eq for ByteString
impl PartialEq for ByteString
impl PartialEq<Vec<u8>> for ByteString
impl PartialEq<ByteString> for Vec<u8>
impl PartialEq<[u8]> for ByteString
impl PartialEq<ByteString> for [u8]
impl PartialEq<&[u8]> for ByteString
impl PartialEq<ByteString> for &[u8]
impl PartialEq<String> for ByteString
impl PartialEq<ByteString> for String
impl PartialEq<str> for ByteString
impl PartialEq<ByteString> for str
impl PartialEq<&str> for ByteString
impl PartialEq<ByteString> for &str
impl PartialEq<ByteStr> for ByteString
impl PartialEq<ByteString> for ByteStr
impl PartialOrd<ByteStr> for ByteString
impl PartialOrd<ByteString> for ByteStr
impl PartialEq<&ByteStr> for ByteString
impl PartialEq<ByteString> for &ByteStr
impl PartialOrd<&ByteStr> for ByteString
impl PartialOrd<ByteString> for &ByteStr
impl<const N: usize> PartialEq<[u8; N]> for ByteString
impl<const N: usize> PartialEq<ByteString> for [u8; N]
impl<const N: usize> PartialEq<&[u8; N]> for ByteString
impl<const N: usize> PartialEq<ByteString> for &[u8; N]
impl PartialEq<Cow<'_, ByteStr>> for ByteString
impl PartialEq<ByteString> for Cow<'_, ByteStr>
impl PartialOrd<Cow<'_, ByteStr>> for ByteString
impl PartialOrd<ByteString> for Cow<'_, ByteStr>
impl PartialEq<Cow<'_, str>> for ByteString
impl PartialEq<ByteString> for Cow<'_, str>
impl PartialOrd<Cow<'_, str>> for ByteString
impl PartialOrd<ByteString> for Cow<'_, str>
impl PartialEq<Cow<'_, [u8]>> for ByteString
impl PartialEq<ByteString> for Cow<'_, [u8]>
impl PartialOrd<Cow<'_, [u8]>> for ByteString
impl PartialOrd<ByteString> for Cow<'_, [u8]>
impl Ord for ByteString
impl PartialOrd for ByteString
```

Source: [`bstr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/bstr.rs#L48).
