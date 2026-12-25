# `std::sync::ReentrantLock` struct

`std::sync::ReentrantLock`.

```rust
pub struct ReentrantLock<T: ?Sized> { /* private fields */ }
```

Nightly-only: `reentrant_lock`.

A re-entrant mutual exclusion lock

This lock will block *other* threads waiting for the lock to become
available. The thread which has already locked the mutex can lock it
multiple times without blocking, preventing a common source of deadlocks.

## Examples

Allow recursively calling a function needing synchronization from within
a callback (this is how [`StdoutLock`](../../io/stdout-lock-struct.md) is currently
implemented):

```rust
#![feature(reentrant_lock)]

use std::cell::RefCell;
use std::sync::ReentrantLock;

pub struct Log {
    data: RefCell<String>,
}

impl Log {
    pub fn append(&self, msg: &str) {
        self.data.borrow_mut().push_str(msg);
    }
}

static LOG: ReentrantLock<Log> = ReentrantLock::new(Log { data: RefCell::new(String::new()) });

pub fn with_log<R>(f: impl FnOnce(&Log) -> R) -> R {
    let log = LOG.lock();
    f(&*log)
}

with_log(|log| {
    log.append("Hello");
    with_log(|log| log.append(" there!"));
});
```

## Trait implementations

```rust
impl<T: Send + ?Sized> Send for ReentrantLock<T>
impl<T: Send + ?Sized> Sync for ReentrantLock<T>
impl<T: UnwindSafe + ?Sized> UnwindSafe for ReentrantLock<T>
impl<T: RefUnwindSafe + ?Sized> RefUnwindSafe for ReentrantLock<T>
impl<T: Debug + ?Sized> Debug for ReentrantLock<T>
impl<T: Default> Default for ReentrantLock<T>
impl<T> From<T> for ReentrantLock<T>
```

Source: [`reentrant_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/reentrant_lock.rs#L81).
