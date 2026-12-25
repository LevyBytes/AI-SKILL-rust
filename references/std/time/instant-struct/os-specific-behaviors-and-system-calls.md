# `std::time::Instant`: platform differences, system calls and monotonicity

## OS-specific behaviors

An `Instant` is a wrapper around system-specific types and it may behave
differently depending on the underlying operating system. For example,
the following snippet is fine on Linux but panics on macOS:

```rust,no_run
use std::time::{Instant, Duration};

let now = Instant::now();
let days_per_10_millennia = 365_2425;
let solar_seconds_per_day = 60 * 60 * 24;
let millennium_in_solar_seconds = 31_556_952_000;
assert_eq!(millennium_in_solar_seconds, days_per_10_millennia * solar_seconds_per_day / 10);

let duration = Duration::new(millennium_in_solar_seconds, 0);
println!("{:?}", now + duration);
```

For cross-platform code, you can comfortably use durations of up to around one hundred years.

## Underlying System calls

The following system calls are [currently](../../io/platform-specific-behavior.md#platform-specific-behavior) being used by `now()` to find out
the current time:

|  Platform |               System call                                            |
|-----------|----------------------------------------------------------------------|
| SGX       | [`insecure_time` usercall](https://edp.fortanix.com/docs/api/fortanix_sgx_abi/struct.Usercalls.html#method.insecure_time). More information on [timekeeping in SGX](https://edp.fortanix.com/docs/concepts/rust-std/#codestdtimecode) |
| UNIX      | [clock_gettime](https://pubs.opengroup.org/onlinepubs/9799919799/functions/clock_getres.html) with `CLOCK_MONOTONIC`                               |
| WASI      | [clock_gettime](https://pubs.opengroup.org/onlinepubs/9799919799/functions/clock_getres.html) with `CLOCK_MONOTONIC`                               |
| Darwin    | [clock_gettime](https://pubs.opengroup.org/onlinepubs/9799919799/functions/clock_getres.html) with `CLOCK_UPTIME_RAW`                              |
| VXWorks   | [clock_gettime](https://pubs.opengroup.org/onlinepubs/9799919799/functions/clock_getres.html) with `CLOCK_MONOTONIC`                               |
| SOLID     | `get_tim`                                                            |
| Windows   | [QueryPerformanceCounter](https://docs.microsoft.com/en-us/windows/win32/api/profileapi/nf-profileapi-queryperformancecounter)                                            |

**Disclaimer:** These system calls might change over time.

> Note: mathematical operations like [`add`](checked-add-checked-sub-and-operators.md) may panic if the underlying
> structure cannot represent the new point in time.

### Monotonicity

On all platforms `Instant` will try to use an OS API that guarantees monotonic behavior
if available, which is the case for all [tier 1](../../../compiler/platform-support/target-lists/what-the-tiers-mean.md) platforms.
In practice such guarantees are – under rare circumstances – broken by hardware, virtualization
or operating system bugs. To work around these bugs and platforms not offering monotonic clocks
[`duration_since`](duration-since-with-checked-and-saturating-forms.md#duration_since), [`elapsed`](now-and-elapsed.md#elapsed) and [`sub`](instant-struct.md) saturate to zero. In older
Rust versions this lead to a panic instead. [`checked_duration_since`](duration-since-with-checked-and-saturating-forms.md#checked_duration_since) can be used to detect and
handle situations where monotonicity is violated, or `Instant`s are subtracted in the wrong order.

This workaround obscures programming errors where earlier and later instants are accidentally
swapped. For this reason future Rust versions may reintroduce panics.

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/time.rs#L156).
