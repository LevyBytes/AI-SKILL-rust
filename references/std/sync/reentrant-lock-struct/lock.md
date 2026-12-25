# `ReentrantLock`: `lock`

```rust
pub fn lock(&self) -> ReentrantLockGuard<'_, T>
```

`impl<T: ?Sized> ReentrantLock<T>`. Nightly-only: `reentrant_lock`.

Acquires the lock, blocking the current thread until it is able to do
so.

This function will block the caller until it is available to acquire
the lock. Upon returning, the thread is the only thread with the lock
held. When the thread calling this method already holds the lock, the
call succeeds without blocking.

## Examples

```rust
#![feature(reentrant_lock)]
use std::cell::Cell;
use std::sync::{Arc, ReentrantLock};
use std::thread;

let lock = Arc::new(ReentrantLock::new(Cell::new(0)));
let c_lock = Arc::clone(&lock);

thread::spawn(move || {
    c_lock.lock().set(10);
}).join().expect("`thread::spawn` should not fail");
assert_eq!(lock.lock().get(), 10);
```

Source: [`reentrant_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/reentrant_lock.rs#L281).
