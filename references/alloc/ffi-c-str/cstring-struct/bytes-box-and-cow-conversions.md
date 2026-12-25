# `CString`: `From` conversions with `Vec<u8>`, `Vec<NonZero<u8>>`, `Box<CStr>` and `Cow<CStr>`

## `From<CString>` for `Vec<u8>`

```rust
impl From<CString> for Vec<u8> {
    fn from(s: CString) -> Vec<u8>;
}
```

Stable since 1.7.0.

Converts a [`CString`](cstring-struct.md) into a [`Vec<u8>`](../../vec/vec-struct/vec-struct.md).

The conversion consumes the [`CString`](cstring-struct.md), and removes the terminating NUL byte.

## `From<Cow<'a, CStr>>` for `CString`

```rust
impl<'a> From<Cow<'a, CStr>> for CString {
    fn from(s: Cow<'a, CStr>) -> Self;
}
```

Stable since 1.28.0.

Converts a `Cow<'a, CStr>` into a `CString`, by copying the contents if they are
borrowed.

## `From<Box<CStr>>` for `CString`

```rust
impl From<Box<CStr>> for CString {
    fn from(s: Box<CStr>) -> CString;
}
```

Stable since 1.18.0.

Converts a [`Box<CStr>`](../../boxed/box-struct/box-struct.md) into a [`CString`](cstring-struct.md) without copying or allocating.

## `From<Vec<NonZero<u8>>>` for `CString`

```rust
impl From<Vec<NonZero<u8>>> for CString {
    fn from(v: Vec<NonZero<u8>>) -> CString;
}
```

Stable since 1.43.0.

Converts a [`Vec<NonZero<u8>>`](../../vec/vec-struct/vec-struct.md) into a [`CString`](cstring-struct.md) without
copying nor checking for inner nul bytes.

## `From<CString>` for `Box<CStr>`

```rust
impl From<CString> for Box<CStr> {
    fn from(s: CString) -> Box<CStr>;
}
```

Stable since 1.20.0.

Converts a [`CString`](cstring-struct.md) into a [`Box<CStr>`](../../boxed/box-struct/box-struct.md) without copying or allocating.

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L741).
