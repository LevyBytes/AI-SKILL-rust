# `Path`: `is_absolute`, `is_relative` and `has_root`

## `is_absolute`

```rust
#[must_use]
pub fn is_absolute(&self) -> bool
```

`impl Path`. Stable since 1.0.0.

Returns `true` if the `Path` is absolute, i.e., if it is independent of
the current directory.

* On Unix, a path is absolute if it starts with the root, so
`is_absolute` and [`has_root`](#has_root) are equivalent.

* On Windows, a path is absolute if it has a prefix and starts with the
root: `c:\windows` is absolute, while `c:temp` and `\temp` are not.

### Examples

```rust
use std::path::Path;

assert!(!Path::new("foo.txt").is_absolute());
```

## `is_relative`

```rust
#[must_use]
pub fn is_relative(&self) -> bool
```

`impl Path`. Stable since 1.0.0.

Returns `true` if the `Path` is relative, i.e., not absolute.

See [`is_absolute`](#is_absolute)'s documentation for more details.

### Examples

```rust
use std::path::Path;

assert!(Path::new("foo.txt").is_relative());
```

## `has_root`

```rust
#[must_use]
pub fn has_root(&self) -> bool
```

`impl Path`. Stable since 1.0.0.

Returns `true` if the `Path` has a root.

* On Unix, a path has a root if it begins with `/`.

* On Windows, a path has a root if it:
    * has no prefix and begins with a separator, e.g., `\windows`
    * has a prefix followed by a separator, e.g., `c:\windows` but not `c:windows`
    * has any non-disk prefix, e.g., `\\server\share`

### Examples

```rust
use std::path::Path;

assert!(Path::new("/etc/passwd").has_root());
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L2554).
