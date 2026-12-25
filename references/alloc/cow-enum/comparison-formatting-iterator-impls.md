# Traits implemented by `Cow`: comparison and marker, formatting and iterator

## Comparison, cloning, hashing and marker traits

```rust
impl<B: ?Sized + ToOwned> Clone for Cow<'_, B>
impl<B> Eq for Cow<'_, B> where B: Eq + ToOwned + ?Sized
impl<B> Ord for Cow<'_, B> where B: Ord + ToOwned + ?Sized
impl<'a, 'b, B, C> PartialEq<Cow<'b, C>> for Cow<'a, B> where B: PartialEq<C> + ToOwned + ?Sized, C: ToOwned + ?Sized
impl<'a, B> PartialOrd for Cow<'a, B> where B: PartialOrd + ToOwned + ?Sized
impl<B> Default for Cow<'_, B> where B: ToOwned<Owned: Default> + ?Sized
impl<B> Hash for Cow<'_, B> where B: Hash + ToOwned + ?Sized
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
impl PartialEq<Cow<'_, ByteStr>> for &ByteStr
impl PartialEq<&ByteStr> for Cow<'_, ByteStr>
impl PartialOrd<Cow<'_, ByteStr>> for &ByteStr
impl PartialOrd<&ByteStr> for Cow<'_, ByteStr>
impl PartialEq<Cow<'_, str>> for &ByteStr
impl PartialEq<&ByteStr> for Cow<'_, str>
impl PartialOrd<Cow<'_, str>> for &ByteStr
impl PartialOrd<&ByteStr> for Cow<'_, str>
impl PartialEq<Cow<'_, [u8]>> for &ByteStr
impl PartialEq<&ByteStr> for Cow<'_, [u8]>
impl PartialOrd<Cow<'_, [u8]>> for &ByteStr
impl PartialOrd<&ByteStr> for Cow<'_, [u8]>
impl PartialEq<Cow<'_, CStr>> for CString
impl PartialEq<Cow<'_, CStr>> for CStr
impl PartialEq<CStr> for Cow<'_, CStr>
impl PartialEq<&CStr> for Cow<'_, CStr>
impl PartialEq<CString> for Cow<'_, CStr>
impl PartialEq<str> for Cow<'_, str>
impl PartialEq<Cow<'_, str>> for str
impl PartialEq<&str> for Cow<'_, str>
impl PartialEq<Cow<'_, str>> for &str
impl PartialEq<String> for Cow<'_, str>
impl PartialEq<Cow<'_, str>> for String
impl<T, U, A: Allocator> PartialEq<Vec<U, A>> for Cow<'_, [T]> where T: PartialEq<U> + Clone
impl<T, U> PartialEq<&[U]> for Cow<'_, [T]> where T: PartialEq<U> + Clone
impl<T, U> PartialEq<&mut [U]> for Cow<'_, [T]> where T: PartialEq<U> + Clone
impl<T, U, A: Allocator> PartialEq<Cow<'_, [U]>> for Vec<T, A> where T: PartialEq<U>, U: Clone
impl<T, U> PartialEq<Cow<'_, [U]>> for &[T] where T: PartialEq<U>, U: Clone
impl<T, U> PartialEq<Cow<'_, [U]>> for &mut [T] where T: PartialEq<U>, U: Clone
```

## Formatting and error traits

```rust
impl<B> Debug for Cow<'_, B> where B: Debug + ToOwned<Owned: Debug> + ?Sized
impl<B> Display for Cow<'_, B> where B: Display + ToOwned<Owned: Display> + ?Sized
```

## Iterator traits

```rust
impl<'a> FromIterator<Cow<'a, str>> for Box<str>
impl<'a> FromIterator<Cow<'a, str>> for String
impl<'a> Extend<Cow<'a, str>> for String
impl<'a> FromIterator<char> for Cow<'a, str>
impl<'a, 'b> FromIterator<&'b str> for Cow<'a, str>
impl<'a> FromIterator<String> for Cow<'a, str>
impl<'a> FromIterator<AsciiChar> for Cow<'a, str>
impl<'a, T> FromIterator<T> for Cow<'a, [T]> where T: Clone
```

Source: [`borrow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/borrow.rs#L169).
