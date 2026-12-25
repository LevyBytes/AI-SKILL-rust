# `RwLock`: `read` and `try_read`

## `read`

```rust
pub fn read(&self) -> LockResult<RwLockReadGuard<'_, T>>
```

`impl<T: ?Sized> RwLock<T>`. Stable since 1.0.0.

Locks this `RwLock` with shared read access, blocking the current thread
until it can be acquired.

The calling thread will be blocked until there are no more writers which
hold the lock. There may be other readers currently inside the lock when
this method returns. This method does not provide any guarantees with
respect to the ordering of whether contentious readers or writers will
acquire the lock first.

Returns an RAII guard which will release this thread's shared access
once it is dropped.

### Errors

This function will return an error if the `RwLock` is poisoned. An
`RwLock` is poisoned whenever a writer panics while holding an exclusive
lock. The failure will occur immediately after the lock has been
acquired. The acquired lock guard will be contained in the returned
error.

### Panics

This function might panic when called if the lock is already held by the current thread
in read or write mode.

### Examples

```rust
use std::sync::{Arc, RwLock};
use std::thread;

let lock = Arc::new(RwLock::new(1));
let c_lock = Arc::clone(&lock);

let n = lock.read().unwrap();
assert_eq!(*n, 1);

thread::spawn(move || {
    let r = c_lock.read();
    assert!(r.is_ok());
}).join().unwrap();
```

## `try_read`

```rust
pub fn try_read(&self) -> TryLockResult<RwLockReadGuard<'_, T>>
```

`impl<T: ?Sized> RwLock<T>`. Stable since 1.0.0.

Attempts to acquire this `RwLock` with shared read access.

If the access could not be granted at this time, then `Err` is returned.
Otherwise, an RAII guard is returned which will release the shared access
when it is dropped.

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
not be acquired because it was already locked exclusively.

### Examples

```rust
use std::sync::RwLock;

let lock = RwLock::new(1);

match lock.try_read() {
    Ok(n) => assert_eq!(*n, 1),
    Err(_) => unreachable!(),
};
```

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/rwlock.rs#L408).
