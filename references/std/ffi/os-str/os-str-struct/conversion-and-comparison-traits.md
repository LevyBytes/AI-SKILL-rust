# Traits implemented by `OsStr`: conversion and comparison

## Conversion traits

```rust
impl From<&OsStr> for Box<OsStr>
impl From<&mut OsStr> for Box<OsStr>
impl From<Cow<'_, OsStr>> for Box<OsStr>
impl From<Box<OsStr>> for OsString
impl From<OsString> for Box<OsStr>
impl From<&OsStr> for Arc<OsStr>
impl From<&mut OsStr> for Arc<OsStr>
impl From<&OsStr> for Rc<OsStr>
impl From<&mut OsStr> for Rc<OsStr>
impl<'a> From<&'a OsStr> for Cow<'a, OsStr>
impl<'a> TryFrom<&'a OsStr> for &'a str
impl Borrow<OsStr> for OsString
impl ToOwned for OsStr
impl AsRef<OsStr> for OsStr
impl AsRef<OsStr> for OsString
impl AsRef<OsStr> for str
impl AsRef<OsStr> for String
impl AsRef<OsStr> for Component<'_>
impl AsRef<OsStr> for Components<'_>
impl AsRef<OsStr> for Iter<'_>
impl AsRef<OsStr> for PathBuf
impl AsRef<OsStr> for Path
impl AsRef<Path> for OsStr
```

## Comparison, cloning, hashing and marker traits

```rust
impl<A: Allocator + Clone> Clone for Box<OsStr, A>
impl CloneToUninit for OsStr
impl Default for Box<OsStr>
impl Default for &OsStr
impl PartialEq for OsStr
impl PartialEq<str> for OsStr
impl PartialEq<OsStr> for str
impl Eq for OsStr
impl PartialOrd for OsStr
impl PartialOrd<str> for OsStr
impl Ord for OsStr
impl PartialEq<OsStr> for OsString
impl PartialEq<OsString> for OsStr
impl PartialOrd<OsStr> for OsString
impl PartialOrd<OsString> for OsStr
impl PartialEq<&OsStr> for OsString
impl PartialEq<OsString> for &OsStr
impl PartialOrd<&OsStr> for OsString
impl PartialOrd<OsString> for &OsStr
impl PartialEq<OsStr> for Cow<'_, OsStr>
impl PartialEq<Cow<'_, OsStr>> for OsStr
impl PartialOrd<OsStr> for Cow<'_, OsStr>
impl PartialOrd<Cow<'_, OsStr>> for OsStr
impl PartialEq<&OsStr> for Cow<'_, OsStr>
impl PartialEq<Cow<'_, OsStr>> for &OsStr
impl PartialOrd<&OsStr> for Cow<'_, OsStr>
impl PartialOrd<Cow<'_, OsStr>> for &OsStr
impl Hash for OsStr
impl PartialEq<OsStr> for PathBuf
impl PartialEq<PathBuf> for OsStr
impl PartialOrd<OsStr> for PathBuf
impl PartialOrd<PathBuf> for OsStr
impl PartialEq<&OsStr> for PathBuf
impl PartialEq<PathBuf> for &OsStr
impl PartialOrd<&OsStr> for PathBuf
impl PartialOrd<PathBuf> for &OsStr
impl PartialEq<OsStr> for Path
impl PartialEq<Path> for OsStr
impl PartialOrd<OsStr> for Path
impl PartialOrd<Path> for OsStr
impl PartialEq<&OsStr> for Path
impl PartialEq<Path> for &OsStr
impl PartialOrd<&OsStr> for Path
impl PartialOrd<Path> for &OsStr
impl PartialEq<OsStr> for &Path
impl PartialEq<&Path> for OsStr
impl PartialOrd<OsStr> for &Path
impl PartialOrd<&Path> for OsStr
impl PartialEq<OsStr> for Cow<'_, Path>
impl PartialEq<Cow<'_, Path>> for OsStr
impl PartialOrd<OsStr> for Cow<'_, Path>
impl PartialOrd<Cow<'_, Path>> for OsStr
impl PartialEq<&OsStr> for Cow<'_, Path>
impl PartialEq<Cow<'_, Path>> for &OsStr
impl PartialOrd<&OsStr> for Cow<'_, Path>
impl PartialOrd<Cow<'_, Path>> for &OsStr
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L116).
