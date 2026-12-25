# `Condvar`: `notify_one` and `notify_all`

## `notify_one`

```rust
pub fn notify_one(&self)
```

`impl Condvar`. Stable since 1.0.0.

Wakes up one blocked thread on this condvar.

If there is a blocked thread on this condition variable, then it will
be woken up from its call to [`wait`](wait.md) or [`wait_timeout`](wait-timeout.md). Calls to
`notify_one` are not buffered in any way.

To wake up all threads, see [`notify_all`](#notify_all).

### Examples

```rust
use std::sync::{Arc, Mutex, Condvar};
use std::thread;

let pair = Arc::new((Mutex::new(false), Condvar::new()));
let pair2 = Arc::clone(&pair);

thread::spawn(move || {
    let (lock, cvar) = &*pair2;
    let mut started = lock.lock().unwrap();
    *started = true;
    // We notify the condvar that the value has changed.
    cvar.notify_one();
});

// Wait for the thread to start up.
let (lock, cvar) = &*pair;
let mut started = lock.lock().unwrap();
// As long as the value inside the `Mutex<bool>` is `false`, we wait.
while !*started {
    started = cvar.wait(started).unwrap();
}
```

## `notify_all`

```rust
pub fn notify_all(&self)
```

`impl Condvar`. Stable since 1.0.0.

Wakes up all blocked threads on this condvar.

This method will ensure that any current waiters on the condition
variable are awoken. Calls to `notify_all()` are not buffered in any
way.

To wake up only one thread, see [`notify_one`](#notify_one).

### Examples

```rust
use std::sync::{Arc, Mutex, Condvar};
use std::thread;

let pair = Arc::new((Mutex::new(false), Condvar::new()));
let pair2 = Arc::clone(&pair);

thread::spawn(move || {
    let (lock, cvar) = &*pair2;
    let mut started = lock.lock().unwrap();
    *started = true;
    // We notify the condvar that the value has changed.
    cvar.notify_all();
});

// Wait for the thread to start up.
let (lock, cvar) = &*pair;
let mut started = lock.lock().unwrap();
// As long as the value inside the `Mutex<bool>` is `false`, we wait.
while !*started {
    started = cvar.wait(started).unwrap();
}
```

Source: [`condvar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/condvar.rs#L451).
