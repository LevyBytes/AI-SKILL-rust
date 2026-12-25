# `std::fs::read_link` function

```rust
pub fn read_link<P: AsRef<Path>>(path: P) -> Result<PathBuf>
```

`std::fs::read_link`. Stable since 1.0.0.

Reads a symbolic link, returning the file that the link points to.

## Platform-specific behavior

This function currently corresponds to the `readlink` function on Unix
and the `CreateFile` function with `FILE_FLAG_OPEN_REPARSE_POINT` and
`FILE_FLAG_BACKUP_SEMANTICS` flags on Windows.
Note that, this [may change in the future](../io/platform-specific-behavior.md#platform-specific-behavior).

## Errors

This function will return an error in the following situations, but is not
limited to just these cases:

* `path` is not a symbolic link.
* `path` does not exist.

## Examples

```rust,no_run
use std::fs;

fn main() -> std::io::Result<()> {
    let path = fs::read_link("a.txt")?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L3255).
