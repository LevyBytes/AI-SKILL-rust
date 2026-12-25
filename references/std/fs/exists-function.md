# `std::fs::exists` function

```rust
pub fn exists<P: AsRef<Path>>(path: P) -> Result<bool>
```

`std::fs::exists`. Stable since 1.81.0.

Returns `Ok(true)` if the path points at an existing entity.

This function will traverse symbolic links to query information about the
destination file. In case of broken symbolic links this will return `Ok(false)`.

As opposed to the [`Path::exists`](../path/path-struct/filesystem-queries/exists-and-try-exists.md#exists) method, this will only return `Ok(true)` or `Ok(false)`
if the path was _verified_ to exist or not exist. If its existence can neither be confirmed
nor denied, an `Err(_)` will be propagated instead. This can be the case if e.g. listing
permission is denied on one of the parent directories.

Note that while this avoids some pitfalls of the `exists()` method, it still can not
prevent time-of-check to time-of-use ([TOCTOU](fs-module.md#time-of-check-to-time-of-use-toctou)) bugs. You should only use it in scenarios
where those bugs are not an issue.

## Examples

```rust,no_run
use std::fs;

assert!(!fs::exists("does_not_exist.txt").expect("Can't check existence of file does_not_exist.txt"));
assert!(fs::exists("/root/secret_file.txt").is_err());
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L3841).
