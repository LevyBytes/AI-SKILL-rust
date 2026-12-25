# Traits implemented by `str`: indexing, conversion, comparison and formatting

## Operator traits

```rust
impl<I> Index<I> for str where I: SliceIndex<str>
impl<I> IndexMut<I> for str where I: SliceIndex<str>
```

## Conversion traits

```rust
impl AsRef<str> for str
impl AsMut<str> for str
impl AsRef<ByteStr> for str
impl<'a> TryFrom<&'a ByteStr> for &'a str
impl<'a> TryFrom<&'a mut ByteStr> for &'a mut str
impl<'b> Pattern for &'b str
impl AsRef<[u8]> for str
```

## Comparison, cloning, hashing and marker traits

```rust
impl CloneToUninit for str
impl StructuralPartialEq for str
impl ConstParamTy_ for str
impl PartialEq<str> for ByteStr
impl PartialEq<ByteStr> for str
impl PartialEq<&str> for ByteStr
impl PartialEq<ByteStr> for &str
impl Hash for str
impl Ord for str
impl PartialEq for str
impl Eq for str
impl PartialOrd for str
impl Default for &str
impl Default for &mut str
```

## Formatting and error traits

```rust
impl Debug for str
impl Display for str
impl !Error for &str
```

## Other traits

```rust
impl SliceIndex<str> for RangeFull
impl SliceIndex<str> for Range<usize>
impl SliceIndex<str> for (Bound<usize>, Bound<usize>)
impl SliceIndex<str> for RangeTo<usize>
impl SliceIndex<str> for RangeFrom<usize>
impl SliceIndex<str> for RangeInclusive<usize>
impl SliceIndex<str> for RangeToInclusive<usize>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L989).
