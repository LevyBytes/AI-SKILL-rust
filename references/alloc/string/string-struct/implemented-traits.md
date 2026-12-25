# Traits implemented by `String`: operators, conversions, comparison and formatting

## Operator traits

```rust
impl Add<&str> for String
impl AddAssign<&str> for String
impl<I> Index<I> for String where I: SliceIndex<str>
impl<I> IndexMut<I> for String where I: SliceIndex<str>
impl Deref for String
impl DerefPure for String
impl DerefMut for String
```

## Conversion traits

```rust
impl<'a> From<String> for Box<dyn Error + Send + Sync + 'a>
impl<'a> From<String> for Box<dyn Error + 'a>
impl TryFrom<ByteString> for String
impl<'a> TryFrom<&'a ByteStr> for String
impl TryFrom<CString> for String
impl From<String> for Rc<str>
impl Borrow<str> for String
impl BorrowMut<str> for String
impl<'b> Pattern for &'b String
impl FromStr for String
impl AsRef<str> for String
impl AsMut<str> for String
impl AsRef<[u8]> for String
impl From<&str> for String
impl From<&mut str> for String
impl From<&String> for String
impl From<Box<str>> for String
impl From<String> for Box<str>
impl<'a> From<Cow<'a, str>> for String
impl<'a> From<String> for Cow<'a, str>
impl<'a> From<&'a String> for Cow<'a, str>
impl From<String> for Vec<u8>
impl TryFrom<Vec<u8>> for String
impl From<char> for String
impl From<String> for Arc<str>
```

## Comparison, cloning, hashing and marker traits

```rust
impl PartialEq<String> for ByteString
impl PartialEq<ByteString> for String
impl PartialEq<String> for ByteStr
impl PartialEq<ByteStr> for String
impl StructuralPartialEq for String
impl PartialEq for String
impl PartialOrd for String
impl Eq for String
impl Ord for String
impl Clone for String
impl PartialEq<str> for String
impl PartialEq<String> for str
impl PartialEq<&str> for String
impl PartialEq<String> for &str
impl PartialEq<String> for Cow<'_, str>
impl PartialEq<Cow<'_, str>> for String
impl Default for String
impl Hash for String
```

## Formatting and error traits

```rust
impl Display for String
impl Debug for String
impl Write for String
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L353).
