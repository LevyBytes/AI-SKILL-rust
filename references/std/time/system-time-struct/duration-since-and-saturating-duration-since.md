# `SystemTime`: `duration_since` and `saturating_duration_since`

## `duration_since`

```rust
pub fn duration_since(&self, earlier: SystemTime) -> Result<Duration, SystemTimeError>
```

`impl SystemTime`. Stable since 1.8.0.

Returns the amount of time elapsed from an earlier point in time.

This function may fail because measurements taken earlier are not
guaranteed to always be before later measurements (due to anomalies such
as the system clock being adjusted either forwards or backwards).
[`Instant`](../instant-struct/instant-struct.md) can be used to measure elapsed time without this risk of failure.

If successful, [`Ok(Duration)`](../../../core/result/result-enum/result-enum.md) is returned where the duration represents
the amount of time elapsed from the specified measurement to this one.

Returns an [`Err`](../../../core/result/result-enum/result-enum.md) if `earlier` is later than `self`, and the error
contains how far from `self` the time is.

### Examples

```rust,no_run
use std::time::SystemTime;

let sys_time = SystemTime::now();
let new_sys_time = SystemTime::now();
let difference = new_sys_time.duration_since(sys_time)
    .expect("Clock may have gone backwards");
println!("{difference:?}");
```

## `saturating_duration_since`

```rust
pub fn saturating_duration_since(&self, earlier: SystemTime) -> Duration
```

`impl SystemTime`. Nightly-only: `time_saturating_systemtime`.

Saturating computation of time elapsed from an earlier point in time,
returning [`Duration::ZERO`](../../../core/duration-struct/zero-and-is-zero.md) in the case that `earlier` is later or
equal to `self`.

### Examples

```rust,no_run
#![feature(time_saturating_systemtime)]
use std::time::{Duration, SystemTime};

let now = SystemTime::now();
let prev = now.saturating_sub(Duration::new(1, 0));

// now - prev should return non-zero.
assert_eq!(now.saturating_duration_since(prev), Duration::new(1, 0));
assert!(now.duration_since(prev).is_ok());

// prev - now should return zero (and fail with the non-saturating).
assert_eq!(prev.saturating_duration_since(now), Duration::ZERO);
assert!(prev.duration_since(now).is_err());

// now - now should return zero (and work with the non-saturating).
assert_eq!(now.saturating_duration_since(now), Duration::ZERO);
assert!(now.duration_since(now).is_ok());
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/time.rs#L630).
