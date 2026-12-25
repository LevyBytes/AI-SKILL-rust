# `std::sync::poison::Condvar` struct

`std::sync::poison::Condvar`, also `std::sync::Condvar`.

```rust
pub struct Condvar { /* private fields */ }
```

Stable since 1.0.0.

A Condition Variable

Condition variables represent the ability to block a thread such that it
consumes no CPU time while waiting for an event to occur. Condition
variables are typically associated with a boolean predicate (a condition)
and a mutex. The predicate is always verified inside of the mutex before
determining that a thread must block.

Functions in this module will block the current **thread** of execution.
Note that any attempt to use multiple mutexes on the same condition
variable may result in a runtime panic.

## Examples

```rust
use std::sync::{Arc, Mutex, Condvar};
use std::thread;

let pair = Arc::new((Mutex::new(false), Condvar::new()));
let pair2 = Arc::clone(&pair);

// Inside of our lock, spawn a new thread, and then wait for it to start.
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
while !*started {
    started = cvar.wait(started).unwrap();
}
```

## Trait implementations

```rust
impl UnwindSafe for Condvar
impl RefUnwindSafe for Condvar
impl Debug for Condvar
impl Default for Condvar
```

Source: [`condvar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/condvar.rs#L45).
