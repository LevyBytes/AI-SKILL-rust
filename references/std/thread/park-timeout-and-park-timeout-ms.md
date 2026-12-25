# `std::thread::park_timeout` and `park_timeout_ms`

## `park_timeout`

```rust
pub fn park_timeout(dur: Duration)
```

`std::thread::park_timeout`. Stable since 1.4.0.

Blocks unless or until the current thread's token is made available or
the specified duration has been reached (may wake spuriously).

The semantics of this function are equivalent to [`park`](park-function.md) except
that the thread will be blocked for roughly no longer than `dur`. This
method should not be used for precise timing due to anomalies such as
preemption or platform differences that might not cause the maximum
amount of time waited to be precisely `dur` long.

See the [park documentation](park-function.md) for more details.

### Platform-specific behavior

Platforms which do not support nanosecond precision for sleeping will have
`dur` rounded up to the nearest granularity of time they can sleep for.

### Examples

Waiting for the complete expiration of the timeout:

```rust,no_run
use std::thread::park_timeout;
use std::time::{Instant, Duration};

let timeout = Duration::from_secs(2);
let beginning_park = Instant::now();

let mut timeout_remaining = timeout;
loop {
    park_timeout(timeout_remaining);
    let elapsed = beginning_park.elapsed();
    if elapsed >= timeout {
        break;
    }
    println!("restarting park_timeout after {elapsed:?}");
    timeout_remaining = timeout - elapsed;
}
```

## `park_timeout_ms`

```rust
pub fn park_timeout_ms(ms: u32)
```

`std::thread::park_timeout_ms`. Stable since 1.0.0. Deprecated since 1.6.0: replaced by `std::thread::park_timeout`.

Uses [`park_timeout`](#park_timeout).

Blocks unless or until the current thread's token is made available or
the specified duration has been reached (may wake spuriously).

The semantics of this function are equivalent to [`park`](park-function.md) except
that the thread will be blocked for roughly no longer than `dur`. This
method should not be used for precise timing due to anomalies such as
preemption or platform differences that might not cause the maximum
amount of time waited to be precisely `ms` long.

See the [park documentation](park-function.md) for more detail.

Source: [`functions.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/functions.rs#L599).
