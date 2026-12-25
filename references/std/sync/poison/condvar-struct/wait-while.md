# `Condvar`: `wait_while`

```rust
pub fn wait_while<'a, T, F>(
    &self,
    guard: MutexGuard<'a, T>,
    condition: F,
) -> LockResult<MutexGuard<'a, T>>
where
    F: FnMut(&mut T) -> bool,
```

`impl Condvar`. Stable since 1.42.0.

Blocks the current thread until the provided condition becomes false.

`condition` is checked immediately; if not met (returns `true`), this
will [`wait`](wait.md) for the next notification then check again. This repeats
until `condition` returns `false`, in which case this function returns.

[Unlocks the mutex, blocks the thread and locks again before it returns](wait.md).

## Errors

This function will return an error if the mutex being waited on is
poisoned when this thread re-acquires the lock. For more information,
see information about [poisoning](../mutex-struct/poisoning.md#poisoning) on the [`Mutex`](../mutex-struct/mutex-struct-and-examples.md) type.

## Examples

```rust
use std::sync::{Arc, Mutex, Condvar};
use std::thread;

let pair = Arc::new((Mutex::new(true), Condvar::new()));
let pair2 = Arc::clone(&pair);

thread::spawn(move || {
    let (lock, cvar) = &*pair2;
    let mut pending = lock.lock().unwrap();
    *pending = false;
    // We notify the condvar that the value has changed.
    cvar.notify_one();
});

// Wait for the thread to start up.
let (lock, cvar) = &*pair;
// As long as the value inside the `Mutex<bool>` is `true`, we wait.
let _guard = cvar.wait_while(lock.lock().unwrap(), |pending| { *pending }).unwrap();
```

Source: [`condvar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/condvar.rs#L182).
