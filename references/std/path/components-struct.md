# `std::path::Components`: the iterator and `as_path`

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Components<'a> { /* private fields */ }
```

`std::path::Components`. Stable since 1.0.0.

An iterator over the [`Component`](component-enum.md)s of a [`Path`](path-struct/path-struct.md).

This `struct` is created by the [`components`](path-struct/splitting/components-and-iter.md#components) method on [`Path`](path-struct/path-struct.md).
See its documentation for more.

## Examples

```rust
use std::path::Path;

let path = Path::new("/tmp/foo/bar.txt");

for component in path.components() {
    println!("{component:?}");
}
```

## `as_path`

```rust
#[must_use]
pub fn as_path(&self) -> &'a Path
```

`impl<'a> Components<'a>`. Stable since 1.0.0.

Extracts a slice corresponding to the portion of the path remaining for iteration.

### Examples

```rust
use std::path::Path;

let mut components = Path::new("/tmp/foo/bar.txt").components();
components.next();
components.next();

assert_eq!(Path::new("foo/bar.txt"), components.as_path());
```

## Trait implementations

```rust
impl<'a> Clone for Components<'a>
impl Debug for Components<'_>
impl AsRef<Path> for Components<'_>
impl AsRef<OsStr> for Components<'_>
impl<'a> Iterator for Components<'a>
impl<'a> DoubleEndedIterator for Components<'a>
impl FusedIterator for Components<'_>
impl<'a> PartialEq for Components<'a>
impl Eq for Components<'_>
impl<'a> PartialOrd for Components<'a>
impl Ord for Components<'_>
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L622).
