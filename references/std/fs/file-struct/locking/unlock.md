# `File`: `unlock`

```rust
pub fn unlock(&self) -> Result<()>
```

`impl File`. Stable since 1.89.0.

Release all locks on the file.

All locks are released when the file (along with any other file descriptors/handles
duplicated or inherited from it) is closed. This method allows releasing locks without
closing the file.

If no lock is currently held via this file descriptor/handle, this method may return an
error, or may return successfully without taking any action.

## Platform-specific behavior

This function currently corresponds to the `flock` function on Unix with the `LOCK_UN` flag,
and the `UnlockFile` function on Windows. Note that, this
[may change in the future](../../../io/platform-specific-behavior.md#platform-specific-behavior).

On Windows, locking a file will fail if the file is opened only for append. To lock a file,
open it with one of `.read(true)`, `.read(true).append(true)`, or `.write(true)`.

## Examples

```rust,no_run
use std::fs::File;

fn main() -> std::io::Result<()> {
    let f = File::open("foo.txt")?;
    f.lock()?;
    f.unlock()?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1086).
