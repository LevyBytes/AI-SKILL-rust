# `Path`: `components` and `iter`

## `components`

```rust
pub fn components(&self) -> Components<'_>
```

`impl Path`. Stable since 1.0.0.

Produces an iterator over the [`Component`](../../component-enum.md)s of the path.

When parsing the path, there is a small amount of normalization:

* Repeated separators are ignored, so `a/b` and `a//b` both have
  `a` and `b` as components.

* Occurrences of `.` are normalized away, except if they are at the
  beginning of the path. For example, `a/./b`, `a/b/`, `a/b/.` and
  `a/b` all have `a` and `b` as components, but `./a/b` starts with
  an additional [`CurDir`](../../component-enum.md) component.

* Trailing separators are normalized away, so `/a/b` and `/a/b/` are equivalent.

Note that no other normalization takes place; in particular, `a/c`
and `a/b/../c` are distinct, to account for the possibility that `b`
is a symbolic link (so its parent isn't `a`).

### Examples

```rust
use std::path::{Path, Component};
use std::ffi::OsStr;

let mut components = Path::new("/tmp/foo.txt").components();

assert_eq!(components.next(), Some(Component::RootDir));
assert_eq!(components.next(), Some(Component::Normal(OsStr::new("tmp"))));
assert_eq!(components.next(), Some(Component::Normal(OsStr::new("foo.txt"))));
assert_eq!(components.next(), None)
```

## `iter`

```rust
pub fn iter(&self) -> Iter<'_>
```

`impl Path`. Stable since 1.0.0.

Produces an iterator over the path's components viewed as [`OsStr`](../../../ffi/os-str/os-str-struct/os-str-struct.md)
slices.

For more information about the particulars of how the path is separated
into components, see [`components`](#components).

### Examples

```rust
use std::path::{self, Path};
use std::ffi::OsStr;

let mut it = Path::new("/tmp/foo.txt").iter();
assert_eq!(it.next(), Some(OsStr::new(&path::MAIN_SEPARATOR.to_string())));
assert_eq!(it.next(), Some(OsStr::new("tmp")));
assert_eq!(it.next(), Some(OsStr::new("foo.txt")));
assert_eq!(it.next(), None)
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L3246).
