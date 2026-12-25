# `nonpoison::Mutex`: `lock` and `try_lock`

## `lock`

```rust
pub fn lock(&self) -> MutexGuard<'_, T>
```

`impl<T: ?Sized> Mutex<T>`. Nightly-only: `nonpoison_mutex`.

Acquires a mutex, blocking the current thread until it is able to do so.

This function will block the local thread until it is available to acquire
the mutex. Upon returning, the thread is the only thread with the lock
held. An RAII guard is returned to allow scoped unlock of the lock. When
the guard goes out of scope, the mutex will be unlocked.

The exact behavior on locking a mutex in the thread which already holds
the lock is left unspecified. However, this function will not return on
the second call (it might panic or deadlock, for example).

### Panics

This function might panic when called if the lock is already held by
the current thread.

### Examples

```rust
#![feature(nonpoison_mutex)]

use std::sync::{Arc, nonpoison::Mutex};
use std::thread;

let mutex = Arc::new(Mutex::new(0));
let c_mutex = Arc::clone(&mutex);

thread::spawn(move || {
    *c_mutex.lock() = 10;
}).join().expect("`thread::spawn` should not fail");
assert_eq!(*mutex.lock(), 10);
```

## `try_lock`

```rust
pub fn try_lock(&self) -> TryLockResult<MutexGuard<'_, T>>
```

`impl<T: ?Sized> Mutex<T>`. Nightly-only: `nonpoison_mutex`.

Attempts to acquire this lock.

This function does not block. If the lock could not be acquired at this time, then
[`WouldBlock`](../try-lock-result-and-would-block.md) is returned. Otherwise, an RAII guard is returned.

The lock will be unlocked when the guard is dropped.

### Errors

If the mutex could not be acquired because it is already locked, then this call will return
the [`WouldBlock`](../try-lock-result-and-would-block.md) error.

### Examples

```rust
use std::sync::{Arc, Mutex};
use std::thread;

let mutex = Arc::new(Mutex::new(0));
let c_mutex = Arc::clone(&mutex);

thread::spawn(move || {
    let mut lock = c_mutex.try_lock();
    if let Ok(ref mut mutex) = lock {
        **mutex = 10;
    } else {
        println!("try_lock failed");
    }
}).join().expect("`thread::spawn` should not fail");
assert_eq!(*mutex.lock().unwrap(), 10);
```

Source: [`mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/mutex.rs#L284).
