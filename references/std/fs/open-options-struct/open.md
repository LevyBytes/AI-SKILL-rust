# `OpenOptions`: `open`

```rust
pub fn open<P: AsRef<Path>>(&self, path: P) -> Result<File>
```

`impl OpenOptions`. Stable since 1.0.0.

Opens a file at `path` with the options specified by `self`.

## Errors

This function will return an error under a number of different
circumstances. Some of these error conditions are listed here, together
with their [`io::ErrorKind`](../../../core/io/error-kind-enum/error-kind-enum.md). The mapping to [`io::ErrorKind`](../../../core/io/error-kind-enum/error-kind-enum.md)s is not
part of the compatibility contract of the function.

* [`NotFound`](../../../core/io/error-kind-enum/error-kind-enum.md): The specified file does not exist and neither `create`
  or `create_new` is set.
* [`NotFound`](../../../core/io/error-kind-enum/error-kind-enum.md): One of the directory components of the file path does
  not exist.
* [`PermissionDenied`](../../../core/io/error-kind-enum/error-kind-enum.md): The user lacks permission to get the specified
  access rights for the file.
* [`PermissionDenied`](../../../core/io/error-kind-enum/error-kind-enum.md): The user lacks permission to open one of the
  directory components of the specified path.
* [`AlreadyExists`](../../../core/io/error-kind-enum/error-kind-enum.md): `create_new` was specified and the file already
  exists.
* [`InvalidInput`](../../../core/io/error-kind-enum/error-kind-enum.md): Invalid combinations of open options (truncate
  without write access, create without write or append access,
  no access mode set, etc.).

The following errors don't match any existing [`io::ErrorKind`](../../../core/io/error-kind-enum/error-kind-enum.md) at the moment:

* One of the directory components of the specified file path
  was not, in fact, a directory.
* Filesystem-level errors: full disk, write permission
  requested on a read-only file system, exceeded disk quota, too many
  open files, too long filename, too many symbolic links in the
  specified path (Unix-like systems only), etc.

## Examples

```rust,no_run
use std::fs::OpenOptions;

let file = OpenOptions::new().read(true).open("foo.txt");
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2159).
