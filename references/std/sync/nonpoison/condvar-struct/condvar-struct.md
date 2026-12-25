# `std::sync::nonpoison::Condvar` struct

`std::sync::nonpoison::Condvar`.

```rust
pub struct Condvar { /* private fields */ }
```

Nightly-only: `nonpoison_condvar`.

A Condition Variable

For more information about condition variables, check out the documentation for the poisoning
variant of this type at [`poison::Condvar`](../../poison/condvar-struct/condvar-struct.md).

## Examples

Note that this `Condvar` does **not** propagate information about threads that panic while
holding a lock. If you need this functionality, see [`poison::Mutex`](../../poison/mutex-struct/mutex-struct-and-examples.md) and [`poison::Condvar`](../../poison/condvar-struct/condvar-struct.md).

```rust
#![feature(nonpoison_mutex)]
#![feature(nonpoison_condvar)]

use std::sync::nonpoison::{Mutex, Condvar};
use std::sync::Arc;
use std::thread;

let pair = Arc::new((Mutex::new(false), Condvar::new()));
let pair2 = Arc::clone(&pair);

// Inside of our lock, spawn a new thread, and then wait for it to start.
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
while !*started {
    cvar.wait(&mut started);
}
```

## Trait implementations

```rust
impl Debug for Condvar
impl Default for Condvar
```

Source: [`condvar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/condvar.rs#L49).
