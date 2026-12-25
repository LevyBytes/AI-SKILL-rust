# `SystemTime`: `now` and `elapsed`

## `now`

```rust
#[must_use]
pub fn now() -> SystemTime
```

`impl SystemTime`. Stable since 1.8.0.

Returns the system time corresponding to "now".

### Examples

```rust
use std::time::SystemTime;

let sys_time = SystemTime::now();
```

## `elapsed`

```rust
pub fn elapsed(&self) -> Result<Duration, SystemTimeError>
```

`impl SystemTime`. Stable since 1.8.0.

Returns the difference from this system time to the
current clock time.

This function may fail as the underlying system clock is susceptible to
drift and updates (e.g., the system clock could go backwards), so this
function might not always succeed. If successful, [`Ok(Duration)`](../../../core/result/result-enum/result-enum.md) is
returned where the duration represents the amount of time elapsed from
this time measurement to the current time.

To measure elapsed time reliably, use [`Instant`](../instant-struct/instant-struct.md) instead.

Returns an [`Err`](../../../core/result/result-enum/result-enum.md) if `self` is later than the current system time, and
the error contains how far from the current system time `self` is.

### Examples

```rust,no_run
use std::thread::sleep;
use std::time::{Duration, SystemTime};

let sys_time = SystemTime::now();
let one_sec = Duration::from_secs(1);
sleep(one_sec);
assert!(sys_time.elapsed().unwrap() >= one_sec);
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/time.rs#L601).
