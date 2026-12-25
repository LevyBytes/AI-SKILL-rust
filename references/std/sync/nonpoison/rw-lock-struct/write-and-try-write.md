# `nonpoison::RwLock`: `write` and `try_write`

## `write`

```rust
pub fn write(&self) -> RwLockWriteGuard<'_, T>
```

`impl<T: ?Sized> RwLock<T>`. Nightly-only: `nonpoison_rwlock`.

Locks this `RwLock` with exclusive write access, blocking the current
thread until it can be acquired.

This function will not return while other writers or other readers
currently have access to the lock.

Returns an RAII guard which will drop the write access of this `RwLock`
when dropped.

### Panics

This function might panic when called if the lock is already held by the current thread.

### Examples

```rust
#![feature(nonpoison_rwlock)]

use std::sync::nonpoison::RwLock;

let lock = RwLock::new(1);

let mut n = lock.write();
*n = 2;

assert!(lock.try_read().is_err());
```

## `try_write`

```rust
pub fn try_write(&self) -> TryLockResult<RwLockWriteGuard<'_, T>>
```

`impl<T: ?Sized> RwLock<T>`. Nightly-only: `nonpoison_rwlock`.

Attempts to lock this `RwLock` with exclusive write access.

If the lock could not be acquired at this time, then `Err` is returned.
Otherwise, an RAII guard is returned which will release the lock when
it is dropped.

This function does not block.

This function does not provide any guarantees with respect to the ordering
of whether contentious readers or writers will acquire the lock first.

### Errors

This function will return the [`WouldBlock`](../try-lock-result-and-would-block.md) error if the `RwLock` could
not be acquired because it was already locked.

### Examples

```rust
#![feature(nonpoison_rwlock)]

use std::sync::nonpoison::RwLock;

let lock = RwLock::new(1);

let n = lock.read();
assert_eq!(*n, 1);

assert!(lock.try_write().is_err());
```

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/rwlock.rs#L396).
