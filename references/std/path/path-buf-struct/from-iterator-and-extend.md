# `PathBuf`: `FromIterator` and `Extend`

## `FromIterator<P>` for `PathBuf`

```rust
impl<P: AsRef<Path>> FromIterator<P> for PathBuf {
    fn from_iter<I: IntoIterator<Item = P>>(iter: I) -> PathBuf;
}
```

Stable since 1.0.0.

Creates a new `PathBuf` from the [`Path`](../path-struct/path-struct.md) elements of an iterator.

This uses [`push`](push.md) to add each element, so can be used to adjoin multiple path
[components](../components-struct.md).

### Examples

```rust
# use std::path::PathBuf;
let path = PathBuf::from_iter(["/tmp", "foo", "bar"]);
assert_eq!(path, PathBuf::from("/tmp/foo/bar"));
```

See documentation for [`push`](push.md) for more details on how the path is constructed.

## `Extend<P>` for `PathBuf`

```rust
impl<P: AsRef<Path>> Extend<P> for PathBuf {
    fn extend<I: IntoIterator<Item = P>>(&mut self, iter: I);
}
```

Stable since 1.0.0.

Extends `self` with [`Path`](../path-struct/path-struct.md) elements from `iter`.

This uses [`push`](push.md) to add each element, so can be used to adjoin multiple path
[components](../components-struct.md).

### Examples

```rust
# use std::path::PathBuf;
let mut path = PathBuf::from("/tmp");
path.extend(["foo", "bar", "file.txt"]);
assert_eq!(path, PathBuf::from("/tmp/foo/bar/file.txt"));
```

See documentation for [`push`](push.md) for more details on how the path is constructed.

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L2038).
