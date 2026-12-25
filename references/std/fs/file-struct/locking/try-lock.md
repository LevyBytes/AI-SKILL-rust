# `File`: `try_lock`

```rust
pub fn try_lock(&self) -> Result<(), TryLockError>
```

`impl File`. Stable since 1.89.0.

Try to acquire an exclusive lock on the file.

Returns `Err(TryLockError::WouldBlock)` if a different lock is already held on this file
(via another handle/descriptor).

This acquires an exclusive lock; no other file handle to this file, in this or any other
process, may acquire another lock.

This lock may be advisory or mandatory. This lock is meant to interact with [`lock`](lock-and-lock-shared.md#lock),
`try_lock`, [`lock_shared`](lock-and-lock-shared.md#lock_shared), [`try_lock_shared`](try-lock-shared.md), and [`unlock`](unlock.md). Its interactions with
other methods, such as [`read`](../../../../alloc/io/read-trait/read.md) and [`write`](../../../../core/io/write-trait/write.md) are platform specific, and it may or may not
cause non-lockholders to block.

If this file handle/descriptor, or a clone of it, already holds a lock, the exact behavior
is unspecified and platform dependent, including the possibility that it will deadlock.
However, if this method returns `Ok(())`, then it has acquired an exclusive lock.

If the file is not open for writing, it is unspecified whether this function returns an error.

The lock will be released when this file (along with any other file descriptors/handles
duplicated or inherited from it) is closed, or if the [`unlock`](unlock.md) method is called.

## Platform-specific behavior

This function currently corresponds to the `flock` function on Unix with the `LOCK_EX` and
`LOCK_NB` flags, and the `LockFileEx` function on Windows with the `LOCKFILE_EXCLUSIVE_LOCK`
and `LOCKFILE_FAIL_IMMEDIATELY` flags. Note that, this
[may change in the future](../../../io/platform-specific-behavior.md#platform-specific-behavior).

[Windows: a file opened only for append cannot be locked](unlock.md#platform-specific-behavior).

## Examples

```rust,no_run
use std::fs::{File, TryLockError};

fn main() -> std::io::Result<()> {
    let f = File::create("foo.txt")?;
    // Explicit handling of the WouldBlock error
    match f.try_lock() {
        Ok(_) => (),
        Err(TryLockError::WouldBlock) => (), // Lock not acquired
        Err(TryLockError::Error(err)) => return Err(err),
    }
    // Alternately, propagate the error as an io::Error
    f.try_lock()?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L985).
