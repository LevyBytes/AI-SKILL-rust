# `PathBuf`: conversions with strings, `OsString` and `Box<Path>`

## `From<Box<Path>>` for `PathBuf`

```rust
impl From<Box<Path>> for PathBuf {
    fn from(boxed: Box<Path>) -> PathBuf;
}
```

Stable since 1.18.0.

Converts a [`Box<Path>`](../../../alloc/boxed/box-struct/box-struct.md) into a [`PathBuf`](path-buf-struct.md).

This conversion does not allocate or copy memory.

## `From<PathBuf>` for `Box<Path>`

```rust
impl From<PathBuf> for Box<Path> {
    fn from(p: PathBuf) -> Box<Path>;
}
```

Stable since 1.20.0.

Converts a [`PathBuf`](path-buf-struct.md) into a [`Box<Path>`](../../../alloc/boxed/box-struct/box-struct.md).

This conversion currently should not allocate memory,
but this behavior is not guaranteed on all platforms or in all future versions.

## `From<&T>` for `PathBuf`

```rust
impl<T: ?Sized + AsRef<OsStr>> From<&T> for PathBuf {
    fn from(s: &T) -> PathBuf;
}
```

Stable since 1.0.0.

Converts a borrowed [`OsStr`](../../ffi/os-str/os-str-struct/os-str-struct.md) to a [`PathBuf`](path-buf-struct.md).

Allocates a [`PathBuf`](path-buf-struct.md) and copies the data into it.

## `From<OsString>` for `PathBuf`

```rust
impl From<OsString> for PathBuf {
    fn from(s: OsString) -> PathBuf;
}
```

Stable since 1.0.0.

Converts an [`OsString`](../../ffi/os-str/os-string-struct/os-string-struct.md) into a [`PathBuf`](path-buf-struct.md).

This conversion does not allocate or copy memory.

## `From<PathBuf>` for `OsString`

```rust
impl From<PathBuf> for OsString {
    fn from(path_buf: PathBuf) -> OsString;
}
```

Stable since 1.14.0.

Converts a [`PathBuf`](path-buf-struct.md) into an [`OsString`](../../ffi/os-str/os-string-struct/os-string-struct.md)

This conversion does not allocate or copy memory.

## `From<String>` for `PathBuf`

```rust
impl From<String> for PathBuf {
    fn from(s: String) -> PathBuf;
}
```

Stable since 1.0.0.

Converts a [`String`](../../../alloc/string/string-struct/string-struct.md) into a [`PathBuf`](path-buf-struct.md)

This conversion does not allocate or copy memory.

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L1953).
