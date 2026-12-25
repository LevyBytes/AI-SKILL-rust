# `OsStr`: conversions into `Cow<OsStr>`, `Arc<OsStr>` and `Rc<OsStr>`

## `From<&OsStr>` for `Arc<OsStr>`

```rust
impl From<&OsStr> for Arc<OsStr> {
    fn from(s: &OsStr) -> Arc<OsStr>;
}
```

Stable since 1.24.0.

Copies the string into a newly allocated [`Arc<OsStr>`](../../../../alloc/sync/arc-struct/arc-struct.md).

## `From<&mut OsStr>` for `Arc<OsStr>`

```rust
impl From<&mut OsStr> for Arc<OsStr> {
    fn from(s: &mut OsStr) -> Arc<OsStr>;
}
```

Stable since 1.84.0.

Copies the string into a newly allocated [`Arc<OsStr>`](../../../../alloc/sync/arc-struct/arc-struct.md).

## `From<&OsStr>` for `Rc<OsStr>`

```rust
impl From<&OsStr> for Rc<OsStr> {
    fn from(s: &OsStr) -> Rc<OsStr>;
}
```

Stable since 1.24.0.

Copies the string into a newly allocated [`Rc<OsStr>`](../../../../alloc/rc/rc-struct/rc-struct.md).

## `From<&mut OsStr>` for `Rc<OsStr>`

```rust
impl From<&mut OsStr> for Rc<OsStr> {
    fn from(s: &mut OsStr) -> Rc<OsStr>;
}
```

Stable since 1.84.0.

Copies the string into a newly allocated [`Rc<OsStr>`](../../../../alloc/rc/rc-struct/rc-struct.md).

## `From<&'a OsStr>` for `Cow<'a, OsStr>`

```rust
impl<'a> From<&'a OsStr> for Cow<'a, OsStr> {
    fn from(s: &'a OsStr) -> Cow<'a, OsStr>;
}
```

Stable since 1.28.0.

Converts the string reference into a [`Cow::Borrowed`](../../../../alloc/cow-enum/cow-enum.md).

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L1428).
