# `Path`: conversions with `Box<Path>`

## `From<&Path>` for `Box<Path>`

```rust
impl From<&Path> for Box<Path> {
    fn from(path: &Path) -> Box<Path>;
}
```

Stable since 1.17.0.

Creates a boxed [`Path`](../path-struct.md) from a reference.

This will allocate and clone `path` to it.

## `From<&mut Path>` for `Box<Path>`

```rust
impl From<&mut Path> for Box<Path> {
    fn from(path: &mut Path) -> Box<Path>;
}
```

Stable since 1.84.0.

Creates a boxed [`Path`](../path-struct.md) from a reference.

This will allocate and clone `path` to it.

## `From<Cow<'_, Path>>` for `Box<Path>`

```rust
impl From<Cow<'_, Path>> for Box<Path> {
    fn from(cow: Cow<'_, Path>) -> Box<Path>;
}
```

Stable since 1.45.0.

Creates a boxed [`Path`](../path-struct.md) from a clone-on-write pointer.

Converting from a `Cow::Owned` does not clone or allocate.

## `From<Box<Path>>` for `PathBuf`

```rust
impl From<Box<Path>> for PathBuf {
    fn from(boxed: Box<Path>) -> PathBuf;
}
```

Stable since 1.18.0.

Converts a [`Box<Path>`](../../../../alloc/boxed/box-struct/box-struct.md) into a [`PathBuf`](../../path-buf-struct/path-buf-struct.md).

This conversion does not allocate or copy memory.

## `From<PathBuf>` for `Box<Path>`

```rust
impl From<PathBuf> for Box<Path> {
    fn from(p: PathBuf) -> Box<Path>;
}
```

Stable since 1.20.0.

Converts a [`PathBuf`](../../path-buf-struct/path-buf-struct.md) into a [`Box<Path>`](../../../../alloc/boxed/box-struct/box-struct.md).

This conversion currently should not allocate memory,
but this behavior is not guaranteed on all platforms or in all future versions.

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L1919).
