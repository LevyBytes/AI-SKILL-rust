# `nonpoison::Condvar`: `notify_one` and `notify_all`

## `notify_one`

```rust
pub fn notify_one(&self)
```

`impl Condvar`. Nightly-only: `nonpoison_condvar`.

Wakes up one blocked thread on this condvar.

If there is a blocked thread on this condition variable, then it will
be woken up from its call to [`wait`](wait.md) or [`wait_timeout`](wait-timeout.md). Calls to
`notify_one` are not buffered in any way.

To wake up all threads, see [`notify_all`](#notify_all).

### Examples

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

## `notify_all`

```rust
pub fn notify_all(&self)
```

`impl Condvar`. Nightly-only: `nonpoison_condvar`.

Wakes up all blocked threads on this condvar.

This method will ensure that any current waiters on the condition
variable are awoken. Calls to `notify_all()` are not buffered in any
way.

To wake up only one thread, see [`notify_one`](#notify_one).

### Examples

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
    cvar.notify_all();
});

// Wait for the thread to start up.
let (lock, cvar) = &*pair;
let mut started = lock.lock();
// As long as the value inside the `Mutex<bool>` is `false`, we wait.
while !*started {
    cvar.wait(&mut started);
}
```

Source: [`condvar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/condvar.rs#L382).
