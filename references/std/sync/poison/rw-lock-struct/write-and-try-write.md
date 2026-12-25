# `RwLock`: `write` and `try_write`

## `write`

```rust
pub fn write(&self) -> LockResult<RwLockWriteGuard<'_, T>>
```

`impl<T: ?Sized> RwLock<T>`. Stable since 1.0.0.

Locks this `RwLock` with exclusive write access, blocking the current
thread until it can be acquired.

This function will not return while other writers or other readers
currently have access to the lock.

Returns an RAII guard which will drop the write access of this `RwLock`
when dropped.

### Errors

This function will return an error if the `RwLock` is poisoned. An
`RwLock` is poisoned whenever a writer panics while holding an exclusive
lock. An error will be returned when the lock is acquired. The acquired
lock guard will be contained in the returned error.

### Panics

This function might panic when called if the lock is already held by the current thread
in read or write mode.

### Examples

```rust
use std::sync::RwLock;

let lock = RwLock::new(1);

let mut n = lock.write().unwrap();
*n = 2;

assert!(lock.try_read().is_err());
```

## `try_write`

```rust
pub fn try_write(&self) -> TryLockResult<RwLockWriteGuard<'_, T>>
```

`impl<T: ?Sized> RwLock<T>`. Stable since 1.0.0.

Attempts to lock this `RwLock` with exclusive write access.

If the lock could not be acquired at this time, then `Err` is returned.
Otherwise, an RAII guard is returned which will release the lock when
it is dropped.

This function does not block.

This function does not provide any guarantees with respect to the ordering
of whether contentious readers or writers will acquire the lock first.

### Errors

This function will return the [`Poisoned`](../lock-result-try-lock-result-and-try-lock-error.md) error if the `RwLock` is
poisoned. An `RwLock` is poisoned whenever a writer panics while holding
an exclusive lock. `Poisoned` will only be returned if the lock would
have otherwise been acquired. An acquired lock guard will be contained
in the returned error.

This function will return the [`WouldBlock`](../lock-result-try-lock-result-and-try-lock-error.md) error if the `RwLock` could
not be acquired because it was already locked.

### Examples

```rust
use std::sync::RwLock;

let lock = RwLock::new(1);

let n = lock.read().unwrap();
assert_eq!(*n, 1);

assert!(lock.try_write().is_err());
```

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/rwlock.rs#L501).
