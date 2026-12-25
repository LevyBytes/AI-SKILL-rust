# `nonpoison::Condvar`: `wait`

```rust
pub fn wait<T>(&self, guard: &mut MutexGuard<'_, T>)
```

`impl Condvar`. Nightly-only: `nonpoison_condvar`.

Blocks the current thread until this condition variable receives a
notification.

[Unlocks the mutex, blocks the thread and locks again before it returns](../../poison/condvar-struct/wait.md); [`notify_one`](notify-one-and-notify-all.md#notify_one), [`notify_all`](notify-one-and-notify-all.md#notify_all).

Note that this function is susceptible to spurious wakeups. Condition
variables normally have a boolean predicate associated with them, and
the predicate must always be checked each time this function returns to
protect against spurious wakeups.

## Panics

This function may [`panic!`](../../../macros/panic-macro.md) if it is used with more than one mutex
over time.

## Examples

```rust
#![feature(nonpoison_mutex)]
#![feature(nonpoison_condvar)]

use std::sync::nonpoison::{Mutex, Condvar};
use std::sync::Arc;
use std::thread;

let pair = Arc::new((Mutex::new(false), Condvar::new()));
let pair2 = Arc::clone(&pair);

thread::spawn(move || {
    let (lock, cvar) = &*pair2;
    let mut started = lock.lock();
    *started = true;
    // We notify the condvar that the value has changed.
    cvar.notify_one();
});

// Wait for the thread to start up.
let (lock, cvar) = &*pair;
let mut started = lock.lock();
// As long as the value inside the `Mutex<bool>` is `false`, we wait.
while !*started {
    cvar.wait(&mut started);
}
```

Source: [`condvar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/condvar.rs#L123).
