# `Condvar`: `wait_timeout_ms`

```rust
pub fn wait_timeout_ms<'a, T>(
    &self,
    guard: MutexGuard<'a, T>,
    ms: u32,
) -> LockResult<(MutexGuard<'a, T>, bool)>
```

`impl Condvar`. Stable since 1.0.0. Deprecated since 1.6.0: replaced by `std::sync::Condvar::wait_timeout`.

Waits on this condition variable for a notification, timing out after a
specified duration.

The semantics of this function are equivalent to [`wait`](wait.md)
except that the thread will be blocked for roughly no longer
than `ms` milliseconds. This method should not be used for
precise timing due to anomalies such as preemption or platform
differences that might not cause the maximum amount of time
waited to be precisely `ms`.

Note that the best effort is made to ensure that the time waited is
measured with a monotonic clock, and not affected by the changes made to
the system time.

The returned boolean is `false` only if the timeout is known
to have elapsed.

Like [`wait`](wait.md), the lock specified will be re-acquired when this function
returns, regardless of whether the timeout elapsed or not.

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
loop {
    let result = cvar.wait_timeout_ms(started, 10).unwrap();
    // 10 milliseconds have passed, or maybe the value changed!
    started = result.0;
    if *started == true {
        // We received the notification and the value has been updated, we can leave.
        break
    }
}
```

Source: [`condvar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/condvar.rs#L252).
