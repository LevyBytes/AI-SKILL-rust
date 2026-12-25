# Traits implemented by `PathBuf`

## Operator traits

```rust
impl Deref for PathBuf
impl DerefMut for PathBuf
```

## Conversion traits

```rust
impl From<Box<Path>> for PathBuf
impl From<PathBuf> for Box<Path>
impl<T: ?Sized + AsRef<OsStr>> From<&T> for PathBuf
impl From<OsString> for PathBuf
impl From<PathBuf> for OsString
impl From<String> for PathBuf
impl FromStr for PathBuf
impl Borrow<Path> for PathBuf
impl<'a> From<PathBuf> for Cow<'a, Path>
impl<'a> From<&'a PathBuf> for Cow<'a, Path>
impl<'a> From<Cow<'a, Path>> for PathBuf
impl From<PathBuf> for Arc<Path>
impl From<PathBuf> for Rc<Path>
impl AsRef<OsStr> for PathBuf
impl AsRef<Path> for PathBuf
```

## Comparison, cloning, hashing and marker traits

```rust
impl Clone for PathBuf
impl Default for PathBuf
impl PartialEq for PathBuf
impl PartialEq<str> for PathBuf
impl PartialEq<PathBuf> for str
impl PartialEq<String> for PathBuf
impl PartialEq<PathBuf> for String
impl Hash for PathBuf
impl Eq for PathBuf
impl PartialOrd for PathBuf
impl Ord for PathBuf
impl PartialEq<Path> for PathBuf
impl PartialEq<PathBuf> for Path
impl PartialOrd<Path> for PathBuf
impl PartialOrd<PathBuf> for Path
impl PartialEq<&Path> for PathBuf
impl PartialEq<PathBuf> for &Path
impl PartialOrd<&Path> for PathBuf
impl PartialOrd<PathBuf> for &Path
impl PartialEq<PathBuf> for Cow<'_, Path>
impl PartialEq<Cow<'_, Path>> for PathBuf
impl PartialOrd<PathBuf> for Cow<'_, Path>
impl PartialOrd<Cow<'_, Path>> for PathBuf
impl PartialEq<OsStr> for PathBuf
impl PartialEq<PathBuf> for OsStr
impl PartialOrd<OsStr> for PathBuf
impl PartialOrd<PathBuf> for OsStr
impl PartialEq<&OsStr> for PathBuf
impl PartialEq<PathBuf> for &OsStr
impl PartialOrd<&OsStr> for PathBuf
impl PartialOrd<PathBuf> for &OsStr
impl PartialEq<Cow<'_, OsStr>> for PathBuf
impl PartialEq<PathBuf> for Cow<'_, OsStr>
impl PartialOrd<Cow<'_, OsStr>> for PathBuf
impl PartialOrd<PathBuf> for Cow<'_, OsStr>
impl PartialEq<OsString> for PathBuf
impl PartialEq<PathBuf> for OsString
impl PartialOrd<OsString> for PathBuf
impl PartialOrd<PathBuf> for OsString
```

## Formatting and error traits

```rust
impl Debug for PathBuf
```

## Iterator traits

```rust
impl<P: AsRef<Path>> FromIterator<P> for PathBuf
impl<P: AsRef<Path>> Extend<P> for PathBuf
impl<'a> IntoIterator for &'a PathBuf
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L1215).
