# `PathBuf`: conversions with `Cow<Path>`, `Arc<Path>` and `Rc<Path>`

## `From<PathBuf>` for `Cow<'a, Path>`

```rust
impl<'a> From<PathBuf> for Cow<'a, Path> {
    fn from(s: PathBuf) -> Cow<'a, Path>;
}
```

Stable since 1.6.0.

Creates a clone-on-write pointer from an owned
instance of [`PathBuf`](path-buf-struct.md).

This conversion does not clone or allocate.

## `From<&'a PathBuf>` for `Cow<'a, Path>`

```rust
impl<'a> From<&'a PathBuf> for Cow<'a, Path> {
    fn from(p: &'a PathBuf) -> Cow<'a, Path>;
}
```

Stable since 1.28.0.

Creates a clone-on-write pointer from a reference to
[`PathBuf`](path-buf-struct.md).

This conversion does not clone or allocate.

## `From<Cow<'a, Path>>` for `PathBuf`

```rust
impl<'a> From<Cow<'a, Path>> for PathBuf {
    fn from(p: Cow<'a, Path>) -> Self;
}
```

Stable since 1.28.0.

Converts a clone-on-write pointer to an owned path.

Converting from a `Cow::Owned` does not clone or allocate.

## `From<PathBuf>` for `Arc<Path>`

```rust
impl From<PathBuf> for Arc<Path> {
    fn from(s: PathBuf) -> Arc<Path>;
}
```

Stable since 1.24.0.

Converts a [`PathBuf`](path-buf-struct.md) into an [`Arc<Path>`](../../../alloc/sync/arc-struct/arc-struct.md) by moving the [`PathBuf`](path-buf-struct.md) data
into a new [`Arc`](../../../alloc/sync/arc-struct/arc-struct.md) buffer.

## `From<PathBuf>` for `Rc<Path>`

```rust
impl From<PathBuf> for Rc<Path> {
    fn from(s: PathBuf) -> Rc<Path>;
}
```

Stable since 1.24.0.

Converts a [`PathBuf`](path-buf-struct.md) into an [`Rc<Path>`](../../../alloc/rc/rc-struct/rc-struct.md) by moving the [`PathBuf`](path-buf-struct.md) data into
a new [`Rc`](../../../alloc/rc/rc-struct/rc-struct.md) buffer.

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L2138).
