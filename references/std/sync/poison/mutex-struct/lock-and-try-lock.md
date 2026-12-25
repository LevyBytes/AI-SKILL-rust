# `Mutex`: `lock` and `try_lock`

## `lock`

```rust
pub fn lock(&self) -> LockResult<MutexGuard<'_, T>>
```

`impl<T: ?Sized> Mutex<T>`. Stable since 1.0.0.

Acquires a mutex, blocking the current thread until it is able to do so.

This function will block the local thread until it is available to acquire
the mutex. Upon returning, the thread is the only thread with the lock
held. An RAII guard is returned to allow scoped unlock of the lock. When
the guard goes out of scope, the mutex will be unlocked.

The exact behavior on locking a mutex in the thread which already holds
the lock is left unspecified. However, this function will not return on
the second call (it might panic or deadlock, for example).

### Errors

If another user of this mutex panicked while holding the mutex, then
this call will return an error once the mutex is acquired. The acquired
mutex guard will be contained in the returned error.

### Panics

This function might panic when called if the lock is already held by
the current thread.

### Examples

```rust
use std::sync::{Arc, Mutex};
use std::thread;

let mutex = Arc::new(Mutex::new(0));
let c_mutex = Arc::clone(&mutex);

thread::spawn(move || {
    *c_mutex.lock().unwrap() = 10;
}).join().expect("`thread::spawn` should not fail");
assert_eq!(*mutex.lock().unwrap(), 10);
```

## `try_lock`

```rust
pub fn try_lock(&self) -> TryLockResult<MutexGuard<'_, T>>
```

`impl<T: ?Sized> Mutex<T>`. Stable since 1.0.0.

Attempts to acquire this lock.

If the lock could not be acquired at this time, then [`Err`](../../../../core/result/result-enum/result-enum.md) is returned.
Otherwise, an RAII guard is returned. The lock will be unlocked when the
guard is dropped.

This function does not block.

### Errors

If another user of this mutex panicked while holding the mutex, then
this call will return the [`Poisoned`](../lock-result-try-lock-result-and-try-lock-error.md) error if the mutex would
otherwise be acquired. An acquired lock guard will be contained
in the returned error.

If the mutex could not be acquired because it is already locked, then
this call will return the [`WouldBlock`](../lock-result-try-lock-result-and-try-lock-error.md) error.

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

Source: [`mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/mutex.rs#L490).
