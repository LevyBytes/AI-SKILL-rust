# `Path`: `is_dir`

```rust
#[must_use]
pub fn is_dir(&self) -> bool
```

`impl Path`. Stable since 1.5.0.

Returns `true` if the path exists on disk and is pointing at a directory.

This function will traverse symbolic links to query information about the
destination file.

If you cannot access the metadata of the file, e.g. because of a
permission error or broken symbolic links, this will return `false`.

## Examples

```rust,no_run
use std::path::Path;
assert_eq!(Path::new("./is_a_directory/").is_dir(), true);
assert_eq!(Path::new("a_file.txt").is_dir(), false);
```

## See Also

This is a convenience function that coerces errors to false. If you want to
check errors, call [`fs::metadata`](../../../fs/metadata-and-symlink-metadata.md#metadata) and handle its [`Result`](../../../../core/result/result-enum/result-enum.md). Then call
[`fs::Metadata::is_dir`](../../../fs/metadata-struct/is-dir.md) if it was [`Ok`](../../../../core/result/result-enum/result-enum.md).

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L3644).
