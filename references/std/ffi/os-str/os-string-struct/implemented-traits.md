# Traits implemented by `OsString`: conversion, comparison and formatting

## Operator traits

```rust
impl Index<RangeFull> for OsString
impl IndexMut<RangeFull> for OsString
impl Deref for OsString
impl DerefMut for OsString
```

## Conversion traits

```rust
impl From<String> for OsString
impl<T: ?Sized + AsRef<OsStr>> From<&T> for OsString
impl From<Box<OsStr>> for OsString
impl From<OsString> for Box<OsStr>
impl From<OsString> for Arc<OsStr>
impl From<OsString> for Rc<OsStr>
impl<'a> From<OsString> for Cow<'a, OsStr>
impl<'a> From<&'a OsString> for Cow<'a, OsStr>
impl<'a> From<Cow<'a, OsStr>> for OsString
impl Borrow<OsStr> for OsString
impl AsRef<OsStr> for OsString
impl FromStr for OsString
impl From<OsString> for PathBuf
impl From<PathBuf> for OsString
impl AsRef<Path> for OsString
```

## Comparison, cloning, hashing and marker traits

```rust
impl Default for OsString
impl Clone for OsString
impl PartialEq for OsString
impl PartialEq<str> for OsString
impl PartialEq<OsString> for str
impl PartialEq<&str> for OsString
impl<'a> PartialEq<OsString> for &'a str
impl Eq for OsString
impl PartialOrd for OsString
impl PartialOrd<str> for OsString
impl Ord for OsString
impl Hash for OsString
impl PartialEq<OsStr> for OsString
impl PartialEq<OsString> for OsStr
impl PartialOrd<OsStr> for OsString
impl PartialOrd<OsString> for OsStr
impl PartialEq<&OsStr> for OsString
impl PartialEq<OsString> for &OsStr
impl PartialOrd<&OsStr> for OsString
impl PartialOrd<OsString> for &OsStr
impl PartialEq<OsString> for Cow<'_, OsStr>
impl PartialEq<Cow<'_, OsStr>> for OsString
impl PartialOrd<OsString> for Cow<'_, OsStr>
impl PartialOrd<Cow<'_, OsStr>> for OsString
impl PartialEq<OsString> for PathBuf
impl PartialEq<PathBuf> for OsString
impl PartialOrd<OsString> for PathBuf
impl PartialOrd<PathBuf> for OsString
impl PartialEq<OsString> for Path
impl PartialEq<Path> for OsString
impl PartialOrd<OsString> for Path
impl PartialOrd<Path> for OsString
impl PartialEq<OsString> for &Path
impl PartialEq<&Path> for OsString
impl PartialOrd<OsString> for &Path
impl PartialOrd<&Path> for OsString
impl PartialEq<OsString> for Cow<'_, Path>
impl PartialEq<Cow<'_, Path>> for OsString
impl PartialOrd<OsString> for Cow<'_, Path>
impl PartialOrd<Cow<'_, Path>> for OsString
```

## Formatting and error traits

```rust
impl Debug for OsString
impl Write for OsString
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L94).
