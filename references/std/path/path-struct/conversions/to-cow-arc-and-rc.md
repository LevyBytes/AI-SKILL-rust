# `Path`: conversions into `Cow<Path>`, `Arc<Path>` and `Rc<Path>`

## `From<&'a Path>` for `Cow<'a, Path>`

```rust
impl<'a> From<&'a Path> for Cow<'a, Path> {
    fn from(s: &'a Path) -> Cow<'a, Path>;
}
```

Stable since 1.6.0.

Creates a clone-on-write pointer from a reference to
[`Path`](../path-struct.md).

This conversion does not clone or allocate.

## `From<&Path>` for `Arc<Path>`

```rust
impl From<&Path> for Arc<Path> {
    fn from(s: &Path) -> Arc<Path>;
}
```

Stable since 1.24.0.

Converts a [`Path`](../path-struct.md) into an [`Arc`](../../../../alloc/sync/arc-struct/arc-struct.md) by copying the [`Path`](../path-struct.md) data into a new [`Arc`](../../../../alloc/sync/arc-struct/arc-struct.md) buffer.

## `From<&mut Path>` for `Arc<Path>`

```rust
impl From<&mut Path> for Arc<Path> {
    fn from(s: &mut Path) -> Arc<Path>;
}
```

Stable since 1.84.0.

Converts a [`Path`](../path-struct.md) into an [`Arc`](../../../../alloc/sync/arc-struct/arc-struct.md) by copying the [`Path`](../path-struct.md) data into a new [`Arc`](../../../../alloc/sync/arc-struct/arc-struct.md) buffer.

## `From<&Path>` for `Rc<Path>`

```rust
impl From<&Path> for Rc<Path> {
    fn from(s: &Path) -> Rc<Path>;
}
```

Stable since 1.24.0.

Converts a [`Path`](../path-struct.md) into an [`Rc`](../../../../alloc/rc/rc-struct/rc-struct.md) by copying the [`Path`](../path-struct.md) data into a new [`Rc`](../../../../alloc/rc/rc-struct/rc-struct.md) buffer.

## `From<&mut Path>` for `Rc<Path>`

```rust
impl From<&mut Path> for Rc<Path> {
    fn from(s: &mut Path) -> Rc<Path>;
}
```

Stable since 1.84.0.

Converts a [`Path`](../path-struct.md) into an [`Rc`](../../../../alloc/rc/rc-struct/rc-struct.md) by copying the [`Path`](../path-struct.md) data into a new [`Rc`](../../../../alloc/rc/rc-struct/rc-struct.md) buffer.

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L2126).
