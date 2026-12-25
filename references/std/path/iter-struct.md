# `std::path::Iter`: the iterator and `as_path`

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Iter<'a> { /* private fields */ }
```

`std::path::Iter`. Stable since 1.0.0.

An iterator over the [`Component`](component-enum.md)s of a [`Path`](path-struct/path-struct.md), as [`OsStr`](../ffi/os-str/os-str-struct/os-str-struct.md) slices.

This `struct` is created by the [`iter`](path-struct/splitting/components-and-iter.md#iter) method on [`Path`](path-struct/path-struct.md).
See its documentation for more.

## `as_path`

```rust
#[must_use]
pub fn as_path(&self) -> &'a Path
```

`impl<'a> Iter<'a>`. Stable since 1.0.0.

Extracts a slice corresponding to the portion of the path remaining for iteration.

### Examples

```rust
use std::path::Path;

let mut iter = Path::new("/tmp/foo/bar.txt").iter();
iter.next();
iter.next();

assert_eq!(Path::new("foo/bar.txt"), iter.as_path());
```

## Trait implementations

```rust
impl<'a> Clone for Iter<'a>
impl Debug for Iter<'_>
impl AsRef<Path> for Iter<'_>
impl AsRef<OsStr> for Iter<'_>
impl<'a> Iterator for Iter<'a>
impl<'a> DoubleEndedIterator for Iter<'a>
impl FusedIterator for Iter<'_>
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L649).
