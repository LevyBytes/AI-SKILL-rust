# `File`: `create_new`

```rust
pub fn create_new<P: AsRef<Path>>(path: P) -> Result<File>
```

`impl File`. Stable since 1.77.0.

Creates a new file in read-write mode; error if the file exists.

This function will create a file if it does not exist, or return an error if it does. This
way, if the call succeeds, the file returned is guaranteed to be new.
If a file exists at the target location, creating a new file will fail with [`AlreadyExists`](../../../core/io/error-kind-enum/error-kind-enum.md)
or another error based on the situation. See [`OpenOptions::open`](../open-options-struct/open.md) for a
non-exhaustive list of likely errors.

This option is useful because it is atomic. Otherwise between checking whether a file
exists and creating a new one, the file may have been created by another process (a [TOCTOU](../fs-module.md#time-of-check-to-time-of-use-toctou)
race condition / attack).

This can also be written using
`File::options().read(true).write(true).create_new(true).open(...)`.

## Examples

```rust,no_run
use std::fs::File;
use std::io::Write;

fn main() -> std::io::Result<()> {
    let mut f = File::create_new("foo.txt")?;
    f.write_all("Hello, world!".as_bytes())?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L715).
