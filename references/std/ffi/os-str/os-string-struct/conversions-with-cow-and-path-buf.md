# `OsString`: conversions with `Cow<OsStr>` and `PathBuf`

## `From<OsString>` for `Cow<'a, OsStr>`

```rust
impl<'a> From<OsString> for Cow<'a, OsStr> {
    fn from(s: OsString) -> Cow<'a, OsStr>;
}
```

Stable since 1.28.0.

Moves the string into a [`Cow::Owned`](../../../../alloc/cow-enum/cow-enum.md).

## `From<&'a OsString>` for `Cow<'a, OsStr>`

```rust
impl<'a> From<&'a OsString> for Cow<'a, OsStr> {
    fn from(s: &'a OsString) -> Cow<'a, OsStr>;
}
```

Stable since 1.28.0.

Converts the string reference into a [`Cow::Borrowed`](../../../../alloc/cow-enum/cow-enum.md).

## `From<Cow<'a, OsStr>>` for `OsString`

```rust
impl<'a> From<Cow<'a, OsStr>> for OsString {
    fn from(s: Cow<'a, OsStr>) -> Self;
}
```

Stable since 1.28.0.

Converts a `Cow<'a, OsStr>` into an [`OsString`](os-string-struct.md),
by copying the contents if they are borrowed.

## `From<OsString>` for `PathBuf`

```rust
impl From<OsString> for PathBuf {
    fn from(s: OsString) -> PathBuf;
}
```

Stable since 1.0.0.

Converts an [`OsString`](os-string-struct.md) into a [`PathBuf`](../../../path/path-buf-struct/path-buf-struct.md).

This conversion does not allocate or copy memory.

## `From<PathBuf>` for `OsString`

```rust
impl From<PathBuf> for OsString {
    fn from(path_buf: PathBuf) -> OsString;
}
```

Stable since 1.14.0.

Converts a [`PathBuf`](../../../path/path-buf-struct/path-buf-struct.md) into an [`OsString`](os-string-struct.md)

This conversion does not allocate or copy memory.

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L1477), [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs).
