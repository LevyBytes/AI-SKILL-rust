# `Condvar`: `wait`

```rust
pub fn wait<'a, T>(&self, guard: MutexGuard<'a, T>) -> LockResult<MutexGuard<'a, T>>
```

`impl Condvar`. Stable since 1.0.0.

Blocks the current thread until this condition variable receives a
notification.

This function will atomically unlock the mutex specified (represented by
`guard`) and block the current thread. This means that any calls
to [`notify_one`](notify-one-and-notify-all.md#notify_one) or [`notify_all`](notify-one-and-notify-all.md#notify_all) which happen logically after the
mutex is unlocked are candidates to wake this thread up. When this
function call returns, the lock specified will have been re-acquired.

Note that this function is susceptible to spurious wakeups. Condition
variables normally have a boolean predicate associated with them, and
the predicate must always be checked each time this function returns to
protect against spurious wakeups.

## Errors

This function will return an error if the mutex being waited on is
poisoned when this thread re-acquires the lock. For more information,
see information about [poisoning](../mutex-struct/poisoning.md#poisoning) on the [`Mutex`](../mutex-struct/mutex-struct-and-examples.md) type.

## Panics

This function may [`panic!`](../../../macros/panic-macro.md) if it is used with more than one mutex
over time.

## Examples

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

Source: [`condvar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/condvar.rs#L125).
