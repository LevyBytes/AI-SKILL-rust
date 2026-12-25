# `File`: `lock` and `lock_shared`

## `lock`

```rust
pub fn lock(&self) -> Result<()>
```

`impl File`. Stable since 1.89.0.

Acquire an exclusive lock on the file. Blocks until the lock can be acquired.

This acquires an exclusive lock. No *other* file handle to this file, in this or any other
process, may acquire another lock.
If this file handle/descriptor, or a clone of it, already holds a lock, the exact behavior
is unspecified and platform dependent, including the possibility that it will deadlock.
However, if this method returns, then an exclusive lock is held.

[Advisory or mandatory lock, and how it meets other methods](try-lock.md); [`try_lock`](try-lock.md).

If the file is not open for writing, it is unspecified whether this function returns an error.

[When the lock is released](try-lock.md).

### Platform-specific behavior

This function currently corresponds to the `flock` function on Unix with the `LOCK_EX` flag,
and the `LockFileEx` function on Windows with the `LOCKFILE_EXCLUSIVE_LOCK` flag. Note that,
this [may change in the future](../../../io/platform-specific-behavior.md#platform-specific-behavior).

[Windows: a file opened only for append cannot be locked](unlock.md#platform-specific-behavior).

### Examples

```rust,no_run
use std::fs::File;

fn main() -> std::io::Result<()> {
    let f = File::create("foo.txt")?;
    f.lock()?;
    Ok(())
}
```

## `lock_shared`

```rust
pub fn lock_shared(&self) -> Result<()>
```

`impl File`. Stable since 1.89.0.

Acquire a shared (non-exclusive) lock on the file. Blocks until the lock can be acquired.

This acquires a shared lock. More than one file handle to this file, in this or any other
process, may hold a shared lock, but no *other* file handle may hold an exclusive lock at
the same time.
If this file handle/descriptor, or a clone of it, already holds a lock, the exact
behavior is unspecified and platform dependent, including the possibility that it will
deadlock. However, if this method returns, then a shared lock is held.

[Advisory or mandatory lock, and how it meets other methods](try-lock.md); [`try_lock`](try-lock.md).

[When the lock is released](try-lock.md).

### Platform-specific behavior

This function currently corresponds to the `flock` function on Unix with the `LOCK_SH` flag,
and the `LockFileEx` function on Windows. Note that, this
[may change in the future](../../../io/platform-specific-behavior.md#platform-specific-behavior).

[Windows: a file opened only for append cannot be locked](unlock.md#platform-specific-behavior).

### Examples

```rust,no_run
use std::fs::File;

fn main() -> std::io::Result<()> {
    let f = File::open("foo.txt")?;
    f.lock_shared()?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L868).
