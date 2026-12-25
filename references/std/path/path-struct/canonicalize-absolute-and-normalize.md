# `Path`: `canonicalize`, `absolute` and `normalize_lexically`

## `canonicalize`

```rust
pub fn canonicalize(&self) -> Result<PathBuf>
```

`impl Path`. Stable since 1.5.0.

Returns the canonical, absolute form of the path with all intermediate
components normalized and symbolic links resolved.

This is an alias to [`fs::canonicalize`](../../fs/canonicalize-function.md).

### Errors

This method will return an error in the following situations, but is not
limited to just these cases:

* `path` does not exist.
* A non-final component in path is not a directory.

### Examples

```rust,no_run
use std::path::{Path, PathBuf};

let path = Path::new("/foo/test/../test/bar.rs");
assert_eq!(path.canonicalize().unwrap(), PathBuf::from("/foo/test/bar.rs"));
```

## `absolute`

```rust
pub fn absolute(&self) -> Result<PathBuf>
```

`impl Path`. Nightly-only: `path_absolute_method`.

Makes the path absolute without accessing the filesystem.

This is an alias to [`path::absolute`](../absolute-function.md).

### Errors

This function may return an error in the following situations:

* If the path is syntactically invalid; in particular, if it is empty.
* If getting the [current directory](../../env/current-dir-and-set-current-dir.md#current_dir) fails.

### Examples

```rust,no_run
#![feature(path_absolute_method)]
use std::path::Path;

let path = Path::new("foo/./bar");
let absolute = path.absolute()?;
assert!(absolute.is_absolute());
# Ok::<(), std::io::Error>(())
```

## `normalize_lexically`

```rust
pub fn normalize_lexically(&self) -> Result<PathBuf, NormalizeError>
```

`impl Path`. Nightly-only: `normalize_lexically`.

Normalize a path, including `..` without traversing the filesystem.

Returns an error if normalization would leave leading `..` components.

This function always resolves `..` to the "lexical" parent.
That is "a/b/../c" will always resolve to `a/c` which can change the meaning of the path.
In particular, `a/c` and `a/b/../c` are distinct on many systems because `b` may be a symbolic link, so its parent isn't `a`.

On Windows this will convert all `/` to `\` unless a [verbatim](../prefix-enum/is-verbatim.md) path is given.

[`path::absolute`](../absolute-function.md) is an alternative that preserves `..`.
Or [`Path::canonicalize`](#canonicalize) can be used to resolve any `..` by querying the filesystem.

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L3385).
