# `OsString`: conversions with `String`, `Box<OsStr>`, `Arc<OsStr>` and `Rc<OsStr>`

## `From<String>` for `OsString`

```rust
impl From<String> for OsString {
    fn from(s: String) -> OsString;
}
```

Stable since 1.0.0.

Converts a [`String`](../../../../alloc/string/string-struct/string-struct.md) into an [`OsString`](os-string-struct.md).

This conversion does not allocate or copy memory.

## `From<&T>` for `OsString`

```rust
impl<T: ?Sized + AsRef<OsStr>> From<&T> for OsString {
    fn from(s: &T) -> OsString;
}
```

Stable since 1.0.0.

Copies any value implementing [`AsRef<OsStr>`](../../../../core/convert/as-ref-trait/as-ref-trait-and-method.md)
into a newly allocated [`OsString`](os-string-struct.md).

## `From<Box<OsStr>>` for `OsString`

```rust
impl From<Box<OsStr>> for OsString {
    fn from(boxed: Box<OsStr>) -> OsString;
}
```

Stable since 1.18.0.

Converts a [`Box<OsStr>`](../../../../alloc/boxed/box-struct/box-struct.md) into an [`OsString`](os-string-struct.md) without copying or
allocating.

## `From<OsString>` for `Box<OsStr>`

```rust
impl From<OsString> for Box<OsStr> {
    fn from(s: OsString) -> Box<OsStr>;
}
```

Stable since 1.20.0.

Converts an [`OsString`](os-string-struct.md) into a [`Box<OsStr>`](../../../../alloc/boxed/box-struct/box-struct.md) without copying or allocating.

## `From<OsString>` for `Arc<OsStr>`

```rust
impl From<OsString> for Arc<OsStr> {
    fn from(s: OsString) -> Arc<OsStr>;
}
```

Stable since 1.24.0.

Converts an [`OsString`](os-string-struct.md) into an [`Arc<OsStr>`](../../../../alloc/sync/arc-struct/arc-struct.md) by moving the [`OsString`](os-string-struct.md)
data into a new [`Arc`](../../../../alloc/sync/arc-struct/arc-struct.md) buffer.

## `From<OsString>` for `Rc<OsStr>`

```rust
impl From<OsString> for Rc<OsStr> {
    fn from(s: OsString) -> Rc<OsStr>;
}
```

Stable since 1.24.0.

Converts an [`OsString`](os-string-struct.md) into an [`Rc<OsStr>`](../../../../alloc/rc/rc-struct/rc-struct.md) by moving the [`OsString`](os-string-struct.md)
data into a new [`Rc`](../../../../alloc/rc/rc-struct/rc-struct.md) buffer.

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L608).
