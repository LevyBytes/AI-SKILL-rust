# Traits implemented by `Path`: conversion and comparison

## Conversion traits

```rust
impl AsRef<Path> for Component<'_>
impl AsRef<Path> for Components<'_>
impl AsRef<Path> for Iter<'_>
impl From<&Path> for Box<Path>
impl From<&mut Path> for Box<Path>
impl From<Cow<'_, Path>> for Box<Path>
impl From<Box<Path>> for PathBuf
impl From<PathBuf> for Box<Path>
impl Borrow<Path> for PathBuf
impl<'a> From<&'a Path> for Cow<'a, Path>
impl From<&Path> for Arc<Path>
impl From<&mut Path> for Arc<Path>
impl From<&Path> for Rc<Path>
impl From<&mut Path> for Rc<Path>
impl ToOwned for Path
impl AsRef<OsStr> for Path
impl AsRef<Path> for Path
impl AsRef<Path> for OsStr
impl AsRef<Path> for Cow<'_, OsStr>
impl AsRef<Path> for OsString
impl AsRef<Path> for str
impl AsRef<Path> for String
impl AsRef<Path> for PathBuf
```

## Comparison, cloning, hashing and marker traits

```rust
impl<A: Allocator + Clone> Clone for Box<Path, A>
impl CloneToUninit for Path
impl PartialEq for Path
impl PartialEq<str> for Path
impl PartialEq<Path> for str
impl PartialEq<String> for Path
impl PartialEq<Path> for String
impl Hash for Path
impl Eq for Path
impl PartialOrd for Path
impl Ord for Path
impl PartialEq<Path> for PathBuf
impl PartialEq<PathBuf> for Path
impl PartialOrd<Path> for PathBuf
impl PartialOrd<PathBuf> for Path
impl PartialEq<&Path> for PathBuf
impl PartialEq<PathBuf> for &Path
impl PartialOrd<&Path> for PathBuf
impl PartialOrd<PathBuf> for &Path
impl PartialEq<Path> for Cow<'_, Path>
impl PartialEq<Cow<'_, Path>> for Path
impl PartialOrd<Path> for Cow<'_, Path>
impl PartialOrd<Cow<'_, Path>> for Path
impl PartialEq<&Path> for Cow<'_, Path>
impl PartialEq<Cow<'_, Path>> for &Path
impl PartialOrd<&Path> for Cow<'_, Path>
impl PartialOrd<Cow<'_, Path>> for &Path
impl PartialEq<OsStr> for Path
impl PartialEq<Path> for OsStr
impl PartialOrd<OsStr> for Path
impl PartialOrd<Path> for OsStr
impl PartialEq<&OsStr> for Path
impl PartialEq<Path> for &OsStr
impl PartialOrd<&OsStr> for Path
impl PartialOrd<Path> for &OsStr
impl PartialEq<Cow<'_, OsStr>> for Path
impl PartialEq<Path> for Cow<'_, OsStr>
impl PartialOrd<Cow<'_, OsStr>> for Path
impl PartialOrd<Path> for Cow<'_, OsStr>
impl PartialEq<OsString> for Path
impl PartialEq<Path> for OsString
impl PartialOrd<OsString> for Path
impl PartialOrd<Path> for OsString
impl PartialEq<OsStr> for &Path
impl PartialEq<&Path> for OsStr
impl PartialOrd<OsStr> for &Path
impl PartialOrd<&Path> for OsStr
impl PartialEq<Cow<'_, OsStr>> for &Path
impl PartialEq<&Path> for Cow<'_, OsStr>
impl PartialOrd<Cow<'_, OsStr>> for &Path
impl PartialOrd<&Path> for Cow<'_, OsStr>
impl PartialEq<OsString> for &Path
impl PartialEq<&Path> for OsString
impl PartialOrd<OsString> for &Path
impl PartialOrd<&Path> for OsString
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L2357).
