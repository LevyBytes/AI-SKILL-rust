# `Path`: `exists` and `try_exists`

## `exists`

```rust
#[must_use]
pub fn exists(&self) -> bool
```

`impl Path`. Stable since 1.5.0.

Returns `true` if the path points at an existing entity.

Warning: this method may be error-prone, consider using [`try_exists()`](#try_exists) instead!
It also has a risk of introducing time-of-check to time-of-use ([TOCTOU](../../../fs/fs-module.md#time-of-check-to-time-of-use-toctou)) bugs.

This function will traverse symbolic links to query information about the
destination file.

If you cannot access the metadata of the file, e.g. because of a
permission error or broken symbolic links, this will return `false`.

### Examples

```rust,no_run
use std::path::Path;
assert!(!Path::new("does_not_exist.txt").exists());
```

### See Also

This is a convenience function that coerces errors to false. If you want to
check errors, call [`Path::try_exists`](#try_exists).

## `try_exists`

```rust
pub fn try_exists(&self) -> Result<bool>
```

`impl Path`. Stable since 1.63.0.

Returns `Ok(true)` if the path points at an existing entity.

This function will traverse symbolic links to query information about the
destination file. In case of broken symbolic links this will return `Ok(false)`.

[`Path::exists()`](#exists) only checks whether or not a path was both found and readable. By
contrast, `try_exists` will return `Ok(true)` or `Ok(false)`, respectively, if the path
was _verified_ to exist or not exist. If its existence can neither be confirmed nor
denied, it will propagate an `Err(_)` instead. This can be the case if e.g. listing
permission is denied on one of the parent directories.

Note that while this avoids some pitfalls of the `exists()` method, it still can not
prevent time-of-check to time-of-use ([TOCTOU](../../../fs/fs-module.md#time-of-check-to-time-of-use-toctou)) bugs. You should only use it in scenarios
where those bugs are not an issue.

This is an alias for [`std::fs::exists`](../../../fs/exists-function.md).

### Examples

```rust,no_run
use std::path::Path;
assert!(!Path::new("does_not_exist.txt").try_exists().expect("the path's existence should be verifiable"));
assert!(Path::new("/root/secret_file.txt").try_exists().is_err());
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L3551).
