# `std::path::Component` enum

`std::path::Component`.

```rust
pub enum Component<'a> {
    Prefix(PrefixComponent<'a>),
    RootDir,
    CurDir,
    ParentDir,
    Normal(&'a OsStr),
}
```

Stable since 1.0.0.

A single component of a path.

A `Component` roughly corresponds to a substring between path separators
(`/` or `\`).

This `enum` is created by iterating over [`Components`](components-struct.md), which in turn is
created by the [`components`](path-struct/splitting/components-and-iter.md#components) method on [`Path`](path-struct/path-struct.md).

## Examples

```rust
use std::path::{Component, Path};

let path = Path::new("/tmp/foo/bar.txt");
let components = path.components().collect::<Vec<_>>();
assert_eq!(&components, &[
    Component::RootDir,
    Component::Normal("tmp".as_ref()),
    Component::Normal("foo".as_ref()),
    Component::Normal("bar.txt".as_ref()),
]);
```

## Variants

**`Prefix`**: A Windows path prefix, e.g., `C:` or `\\server\share`.

There is a large variety of prefix types, see [`Prefix`](prefix-enum/prefix-enum.md)'s documentation
for more.

Does not occur on Unix.

**`RootDir`**: The root directory component, appears after any prefix and before anything else.

It represents a separator that designates that a path starts from root.

**`CurDir`**: A reference to the current directory, i.e., `.`.

**`ParentDir`**: A reference to the parent directory, i.e., `..`.

**`Normal`**: A normal component, e.g., `a` and `b` in `a/b`.

This variant is the most common one, it represents references to files
or directories.

## Trait implementations

```rust
impl<'a> Copy for Component<'a>
impl<'a> Clone for Component<'a>
impl<'a> StructuralPartialEq for Component<'a>
impl<'a> PartialEq for Component<'a>
impl<'a> Eq for Component<'a>
impl<'a> PartialOrd for Component<'a>
impl<'a> Ord for Component<'a>
impl<'a> Hash for Component<'a>
impl<'a> Debug for Component<'a>
impl AsRef<OsStr> for Component<'_>
impl AsRef<Path> for Component<'_>
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L528).
