# `nonpoison::Condvar`: `wait_timeout_while`

```rust
pub fn wait_timeout_while<T, F>(
    &self,
    guard: &mut MutexGuard<'_, T>,
    dur: Duration,
    condition: F,
) -> WaitTimeoutResult
where
    F: FnMut(&mut T) -> bool,
```

`impl Condvar`. Nightly-only: `nonpoison_condvar`.

Waits on this condition variable for a notification, timing out after a
specified duration.

The semantics of this function are equivalent to [`wait_while`](wait-while.md) except
that the thread will be blocked for roughly no longer than `dur`. This
method should not be used for precise timing due to anomalies such as
preemption or platform differences that might not cause the maximum
amount of time waited to be precisely `dur`.

[The time waited is measured with a monotonic clock where possible](../../poison/condvar-struct/wait-timeout-ms.md).

The returned [`WaitTimeoutResult`](../../wait-timeout-result-struct.md) value indicates if the timeout is
known to have elapsed without the condition being met.

Like [`wait_while`](wait-while.md), the lock specified will have been re-acquired when this
function returns, regardless of whether the timeout elapsed or not.

## Examples

```rust
#![feature(nonpoison_mutex)]
#![feature(nonpoison_condvar)]

use std::sync::nonpoison::{Mutex, Condvar};
use std::sync::Arc;
use std::thread;
use std::time::Duration;

let pair = Arc::new((Mutex::new(true), Condvar::new()));
let pair2 = Arc::clone(&pair);

thread::spawn(move || {
    let (lock, cvar) = &*pair2;
    let mut pending = lock.lock();
    *pending = false;
    // We notify the condvar that the value has changed.
    cvar.notify_one();
});

// wait for the thread to start up
let (lock, cvar) = &*pair;
let mut guard = lock.lock();
let result = cvar.wait_timeout_while(
    &mut guard,
    Duration::from_millis(100),
    |&mut pending| pending,
);
if result.timed_out() {
    // timed-out without the condition ever evaluating to false.
}
// access the locked mutex via guard
```

Source: [`condvar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/condvar.rs#L317).
