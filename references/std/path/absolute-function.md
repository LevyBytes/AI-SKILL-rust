# `std::path::absolute` function

```rust
pub fn absolute<P: AsRef<Path>>(path: P) -> Result<PathBuf>
```

`std::path::absolute`. Stable since 1.79.0.

Makes the path absolute without accessing the filesystem.

If the path is relative, the current directory is used as the base directory.
All intermediate components will be resolved according to platform-specific
rules, but unlike [`canonicalize`](../fs/canonicalize-function.md), this does not
resolve symlinks and may succeed even if the path does not exist.

If the `path` is empty or getting the
[current directory](../env/current-dir-and-set-current-dir.md#current_dir) fails, then an error will be
returned.

## Platform-specific behavior

On POSIX platforms, the path is resolved using [POSIX semantics](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap04.html#tag_04_16),
except that it stops short of resolving symlinks. This means it will keep `..`
components and trailing separators.

On Windows, for verbatim paths, this will simply return the path as given. For other
paths, this is currently equivalent to calling
[`GetFullPathNameW`](https://docs.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-getfullpathnamew).

On Cygwin, this is currently equivalent to calling [`cygwin_conv_path`](https://cygwin.com/cygwin-api/func-cygwin-conv-path.html)
with mode `CCP_WIN_A_TO_POSIX`, and then being processed like other POSIX platforms.
If a Windows path is given, it will be converted to an absolute POSIX path without
keeping `..`.

Note that these [may change in the future](../io/platform-specific-behavior.md#platform-specific-behavior).

## Errors

This function may return an error in the following situations:

* If `path` is syntactically invalid; in particular, if it is empty.
* If getting the [current directory](../env/current-dir-and-set-current-dir.md#current_dir) fails.

## Examples

### POSIX paths

```rust
# #[cfg(unix)]
fn main() -> std::io::Result<()> {
    use std::path::{self, Path};

    // Relative to absolute
    let absolute = path::absolute("foo/./bar")?;
    assert!(absolute.ends_with("foo/bar"));

    // Absolute to absolute
    let absolute = path::absolute("/foo//test/.././bar.rs")?;
    assert_eq!(absolute, Path::new("/foo/test/../bar.rs"));
    Ok(())
}
# #[cfg(not(unix))]
# fn main() {}
```

### Windows paths

```rust
# #[cfg(windows)]
fn main() -> std::io::Result<()> {
    use std::path::{self, Path};

    // Relative to absolute
    let absolute = path::absolute("foo/./bar")?;
    assert!(absolute.ends_with(r"foo\bar"));

    // Absolute to absolute
    let absolute = path::absolute(r"C:\foo//test\..\./bar.rs")?;

    assert_eq!(absolute, Path::new(r"C:\foo\bar.rs"));
    Ok(())
}
# #[cfg(not(windows))]
# fn main() {}
```

Note that this [may change in the future](../io/platform-specific-behavior.md#platform-specific-behavior).

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L4148).
