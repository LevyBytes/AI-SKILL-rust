# Traits implemented by `OsString`: iterator and I/O

## Iterator traits

```rust
impl Extend<OsString> for OsString
impl<'a> Extend<&'a OsStr> for OsString
impl<'a> Extend<Cow<'a, OsStr>> for OsString
impl FromIterator<OsString> for OsString
impl<'a> FromIterator<&'a OsStr> for OsString
impl<'a> FromIterator<Cow<'a, OsStr>> for OsString
```

## Other traits

```rust
impl OsStringExt for OsString
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L94).
