# Traits implemented by `Cow`: operator and conversion

## Operator traits

```rust
impl<B: ?Sized + ToOwned> Deref for Cow<'_, B>
impl<T: Clone> DerefPure for Cow<'_, T>
impl DerefPure for Cow<'_, str>
impl<T: Clone> DerefPure for Cow<'_, [T]>
impl<'a> Add<&'a str> for Cow<'a, str>
impl<'a> Add for Cow<'a, str>
impl<'a> AddAssign<&'a str> for Cow<'a, str>
impl<'a> AddAssign for Cow<'a, str>
```

## Conversion traits

```rust
impl<'a, B: ?Sized + ToOwned> Borrow<B> for Cow<'a, B>
impl<T: ?Sized + ToOwned> AsRef<T> for Cow<'_, T>
impl<T: Clone> From<Cow<'_, [T]>> for Box<[T]>
impl From<Cow<'_, str>> for Box<str>
impl<'a, 'b> From<Cow<'b, str>> for Box<dyn Error + Send + Sync + 'a>
impl<'a, 'b> From<Cow<'b, str>> for Box<dyn Error + 'a>
impl<'a> From<ByteString> for Cow<'a, ByteStr>
impl<'a> From<&'a ByteString> for Cow<'a, ByteStr>
impl<'a> From<&'a ByteStr> for Cow<'a, ByteStr>
impl<'a> From<Cow<'a, CStr>> for CString
impl From<Cow<'_, CStr>> for Box<CStr>
impl<'a> From<CString> for Cow<'a, CStr>
impl<'a> From<&'a CStr> for Cow<'a, CStr>
impl<'a> From<&'a CString> for Cow<'a, CStr>
impl<'a, B> From<Cow<'a, B>> for Rc<B> where B: ToOwned + ?Sized, Rc<B>: From<&'a B> + From<B::Owned>
impl<'a> From<Cow<'a, str>> for String
impl<'a> From<&'a str> for Cow<'a, str>
impl<'a> From<String> for Cow<'a, str>
impl<'a> From<&'a String> for Cow<'a, str>
impl<'a, B> From<Cow<'a, B>> for Arc<B> where B: ToOwned + ?Sized, Arc<B>: From<&'a B> + From<B::Owned>
impl<'a, T: Clone> From<&'a [T]> for Cow<'a, [T]>
impl<'a, T: Clone, const N: usize> From<&'a [T; N]> for Cow<'a, [T]>
impl<'a, T: Clone> From<Vec<T>> for Cow<'a, [T]>
impl<'a, T: Clone> From<&'a Vec<T>> for Cow<'a, [T]>
impl<'a, T> From<Cow<'a, [T]>> for Vec<T> where [T]: ToOwned<Owned = Vec<T>>
```

Source: [`borrow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/borrow.rs#L169).
