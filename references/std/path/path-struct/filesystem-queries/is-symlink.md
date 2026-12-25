# `Path`: `is_symlink`

```rust
#[must_use]
pub fn is_symlink(&self) -> bool
```

`impl Path`. Stable since 1.58.0.

Returns `true` if the path exists on disk and is pointing at a symbolic link.

This function will not traverse symbolic links.
In case of a broken symbolic link this will also return true.

If you cannot access the directory containing the file, e.g., because of a
permission error, this will return false.

## Examples

```rust,no_run
# #[cfg(unix)] {
use std::path::Path;
use std::os::unix::fs::symlink;

let link_path = Path::new("link");
symlink("/origin_does_not_exist/", link_path).unwrap();
assert_eq!(link_path.is_symlink(), true);
assert_eq!(link_path.exists(), false);
# }
```

## See Also

This is a convenience function that coerces errors to false. If you want to
check errors, call [`fs::symlink_metadata`](../../../fs/metadata-and-symlink-metadata.md#symlink_metadata) and handle its [`Result`](../../../../core/result/result-enum/result-enum.md). Then call
[`fs::Metadata::is_symlink`](../../../fs/metadata-struct/is-symlink.md) if it was [`Ok`](../../../../core/result/result-enum/result-enum.md).

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L3677).
