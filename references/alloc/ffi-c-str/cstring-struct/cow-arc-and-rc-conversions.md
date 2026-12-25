# `CString`: `From` into `Cow<CStr>`, `Arc<CStr>` and `Rc<CStr>`, and `From<&CStr>`

## `From<CString>` for `Cow<'a, CStr>`

```rust
impl<'a> From<CString> for Cow<'a, CStr> {
    fn from(s: CString) -> Cow<'a, CStr>;
}
```

Stable since 1.28.0.

Converts a [`CString`](cstring-struct.md) into an owned [`Cow`](../../cow-enum/cow-enum.md) without copying or allocating.

## `From<&'a CString>` for `Cow<'a, CStr>`

```rust
impl<'a> From<&'a CString> for Cow<'a, CStr> {
    fn from(s: &'a CString) -> Cow<'a, CStr>;
}
```

Stable since 1.28.0.

Converts a `&`[`CString`](cstring-struct.md) into a borrowed [`Cow`](../../cow-enum/cow-enum.md) without copying or allocating.

## `From<CString>` for `Arc<CStr>`

```rust
impl From<CString> for Arc<CStr> {
    fn from(s: CString) -> Arc<CStr>;
}
```

Stable since 1.24.0.

Converts a [`CString`](cstring-struct.md) into an [`Arc<CStr>`](../../sync/arc-struct/arc-struct.md) by moving the [`CString`](cstring-struct.md)
data into a new [`Arc`](../../sync/arc-struct/arc-struct.md) buffer.

## `From<CString>` for `Rc<CStr>`

```rust
impl From<CString> for Rc<CStr> {
    fn from(s: CString) -> Rc<CStr>;
}
```

Stable since 1.24.0.

Converts a [`CString`](cstring-struct.md) into an [`Rc<CStr>`](../../rc/rc-struct/rc-struct.md) by moving the [`CString`](cstring-struct.md)
data into a new [`Rc`](../../rc/rc-struct/rc-struct.md) buffer.

## `From<&CStr>` for `CString`

```rust
impl From<&CStr> for CString {
    fn from(s: &CStr) -> CString;
}
```

Stable since 1.7.0.

Converts a [`&CStr`](../../../core/ffi/cstr-struct/cstr-struct.md) into a [`CString`](cstring-struct.md)
by copying the contents into a new allocation.

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L884).
