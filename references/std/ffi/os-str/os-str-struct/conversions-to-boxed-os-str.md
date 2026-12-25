# `OsStr`: conversions with `Box<OsStr>`

## `From<&OsStr>` for `Box<OsStr>`

```rust
impl From<&OsStr> for Box<OsStr> {
    fn from(s: &OsStr) -> Box<OsStr>;
}
```

Stable since 1.17.0.

Copies the string into a newly allocated [`Box<OsStr>`](../../../../alloc/boxed/box-struct/box-struct.md).

## `From<&mut OsStr>` for `Box<OsStr>`

```rust
impl From<&mut OsStr> for Box<OsStr> {
    fn from(s: &mut OsStr) -> Box<OsStr>;
}
```

Stable since 1.84.0.

Copies the string into a newly allocated [`Box<OsStr>`](../../../../alloc/boxed/box-struct/box-struct.md).

## `From<Cow<'_, OsStr>>` for `Box<OsStr>`

```rust
impl From<Cow<'_, OsStr>> for Box<OsStr> {
    fn from(cow: Cow<'_, OsStr>) -> Box<OsStr>;
}
```

Stable since 1.45.0.

Converts a `Cow<'a, OsStr>` into a [`Box<OsStr>`](../../../../alloc/boxed/box-struct/box-struct.md),
by copying the contents if they are borrowed.

## `From<Box<OsStr>>` for `OsString`

```rust
impl From<Box<OsStr>> for OsString {
    fn from(boxed: Box<OsStr>) -> OsString;
}
```

Stable since 1.18.0.

Converts a [`Box<OsStr>`](../../../../alloc/boxed/box-struct/box-struct.md) into an [`OsString`](../os-string-struct/os-string-struct.md) without copying or
allocating.

## `From<OsString>` for `Box<OsStr>`

```rust
impl From<OsString> for Box<OsStr> {
    fn from(s: OsString) -> Box<OsStr>;
}
```

Stable since 1.20.0.

Converts an [`OsString`](../os-string-struct/os-string-struct.md) into a [`Box<OsStr>`](../../../../alloc/boxed/box-struct/box-struct.md) without copying or allocating.

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L1349).
