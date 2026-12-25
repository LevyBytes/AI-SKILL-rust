# `nonpoison::Condvar`: `wait_timeout`

```rust
pub fn wait_timeout<T>(
    &self,
    guard: &mut MutexGuard<'_, T>,
    dur: Duration,
) -> WaitTimeoutResult
```

`impl Condvar`. Nightly-only: `nonpoison_condvar`.

Waits on this condition variable for a notification, timing out after a
specified duration.

The semantics of this function are equivalent to [`wait`](wait.md) except that
the thread will be blocked for roughly no longer than `dur`. This
method should not be used for precise timing due to anomalies such as
preemption or platform differences that might not cause the maximum
amount of time waited to be precisely `dur`.

Note that the best effort is made to ensure that the time waited is
measured with a monotonic clock, and not affected by the changes made to
the system time. This function is susceptible to spurious wakeups.
Condition variables normally have a boolean predicate associated with
them, and the predicate must always be checked each time this function
returns to protect against spurious wakeups.  Furthermore, since the timeout
is given relative to the moment this function is called, it needs to be adjusted
when this function is called in a loop. The [`wait_timeout_while`](wait-timeout-while.md) method
lets you wait with a timeout while a predicate is true, taking care of all these concerns.

The returned [`WaitTimeoutResult`](../../wait-timeout-result-struct.md) value indicates if the timeout is
known to have elapsed.

Like [`wait`](wait.md), the lock specified will have been re-acquired when this function
returns, regardless of whether the timeout elapsed or not.

## Examples

```rust
#![feature(nonpoison_mutex)]
#![feature(nonpoison_condvar)]

use std::sync::nonpoison::{Mutex, Condvar};
use std::sync::Arc;
use std::thread;
use std::time::Duration;

let pair = Arc::new((Mutex::new(false), Condvar::new()));
let pair2 = Arc::clone(&pair);

thread::spawn(move || {
    let (lock, cvar) = &*pair2;
    let mut started = lock.lock();
    *started = true;
    // We notify the condvar that the value has changed.
    cvar.notify_one();
});

// wait for the thread to start up
let (lock, cvar) = &*pair;
let mut started = lock.lock();
// as long as the value inside the `Mutex<bool>` is `false`, we wait
loop {
    let result = cvar.wait_timeout(&mut started, Duration::from_millis(10));
    // 10 milliseconds have passed, or maybe the value changed!
    if *started == true {
        // We received the notification and the value has been updated, we can leave.
        break
    }
}
```

Source: [`condvar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/condvar.rs#L247).
