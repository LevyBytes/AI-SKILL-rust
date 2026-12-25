# `Path`: `is_file`

```rust
#[must_use]
pub fn is_file(&self) -> bool
```

`impl Path`. Stable since 1.5.0.

Returns `true` if the path exists on disk and is pointing at a regular file.

This function will traverse symbolic links to query information about the
destination file.

If you cannot access the metadata of the file, e.g. because of a
permission error or broken symbolic links, this will return `false`.

## Examples

```rust,no_run
use std::path::Path;
assert_eq!(Path::new("./is_a_directory/").is_file(), false);
assert_eq!(Path::new("a_file.txt").is_file(), true);
```

## See Also

This is a convenience function that coerces errors to false. If you want to
check errors, call [`fs::metadata`](../../../fs/metadata-and-symlink-metadata.md#metadata) and handle its [`Result`](../../../../core/result/result-enum/result-enum.md). Then call
[`fs::Metadata::is_file`](../../../fs/metadata-struct/is-file.md) if it was [`Ok`](../../../../core/result/result-enum/result-enum.md).

When the goal is simply to read from (or write to) the source, the most
reliable way to test the source can be read (or written to) is to open
it. Only using `is_file` can break workflows like `diff <( prog_a )` on
a Unix-like system for example. See [`fs::File::open`](../../../fs/file-struct/open-and-open-buffered.md#open) or
[`fs::OpenOptions::open`](../../../fs/open-options-struct/open.md) for more information.

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L3617).
