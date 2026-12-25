# `File`: `try_lock_shared`

```rust
pub fn try_lock_shared(&self) -> Result<(), TryLockError>
```

`impl File`. Stable since 1.89.0.

Try to acquire a shared (non-exclusive) lock on the file.

Returns `Err(TryLockError::WouldBlock)` if a different lock is already held on this file
(via another handle/descriptor).

This acquires a shared lock; more than one file handle, in this or any other process, may
hold a shared lock, but none may hold an exclusive lock at the same time.

[Advisory or mandatory lock, and how it meets other methods](try-lock.md); [`try_lock`](try-lock.md).

If this file handle, or a clone of it, already holds a lock, the exact behavior is
unspecified and platform dependent, including the possibility that it will deadlock.
However, if this method returns `Ok(())`, then it has acquired a shared lock.

[When the lock is released](try-lock.md).

## Platform-specific behavior

This function currently corresponds to the `flock` function on Unix with the `LOCK_SH` and
`LOCK_NB` flags, and the `LockFileEx` function on Windows with the
`LOCKFILE_FAIL_IMMEDIATELY` flag. Note that, this
[may change in the future](../../../io/platform-specific-behavior.md#platform-specific-behavior).

[Windows: a file opened only for append cannot be locked](unlock.md#platform-specific-behavior).

## Examples

```rust,no_run
use std::fs::{File, TryLockError};

fn main() -> std::io::Result<()> {
    let f = File::open("foo.txt")?;
    // Explicit handling of the WouldBlock error
    match f.try_lock_shared() {
        Ok(_) => (),
        Err(TryLockError::WouldBlock) => (), // Lock not acquired
        Err(TryLockError::Error(err)) => return Err(err),
    }
    // Alternately, propagate the error as an io::Error
    f.try_lock_shared()?;

    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1049).
