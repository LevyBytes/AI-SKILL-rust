# `nonpoison::Condvar`: `wait_while`

```rust
pub fn wait_while<T, F>(&self, guard: &mut MutexGuard<'_, T>, condition: F)
where
    F: FnMut(&mut T) -> bool,
```

`impl Condvar`. Nightly-only: `nonpoison_condvar`.

Blocks the current thread until the provided condition becomes false.

`condition` is checked immediately; if not met (returns `true`), this
will [`wait`](wait.md) for the next notification then check again. This repeats
until `condition` returns `false`, in which case this function returns.

[Unlocks the mutex, blocks the thread and locks again before it returns](../../poison/condvar-struct/wait.md); [`notify_one`](notify-one-and-notify-all.md#notify_one), [`notify_all`](notify-one-and-notify-all.md#notify_all).

## Examples

```rust
#![feature(nonpoison_mutex)]
#![feature(nonpoison_condvar)]

use std::sync::nonpoison::{Mutex, Condvar};
use std::sync::Arc;
use std::thread;

let pair = Arc::new((Mutex::new(true), Condvar::new()));
let pair2 = Arc::clone(&pair);

thread::spawn(move || {
    let (lock, cvar) = &*pair2;
    let mut pending = lock.lock();
    *pending = false;
    // We notify the condvar that the value has changed.
    cvar.notify_one();
});

// Wait for the thread to start up.
let (lock, cvar) = &*pair;
// As long as the value inside the `Mutex<bool>` is `true`, we wait.
let mut guard = lock.lock();
cvar.wait_while(&mut guard, |pending| { *pending });
```

Source: [`condvar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/condvar.rs#L174).
