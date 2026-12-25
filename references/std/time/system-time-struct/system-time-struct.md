# `std::time::SystemTime` struct

`std::time::SystemTime`.

```rust
pub struct SystemTime(/* private fields */);
```

Stable since 1.8.0.

A measurement of the system clock, useful for talking to
external entities like the file system or other processes.

Distinct from the [`Instant`](../instant-struct/instant-struct.md) type, this time measurement **is not
monotonic**. This means that you can save a file to the file system, then
save another file to the file system, **and the second file has a
`SystemTime` measurement earlier than the first**. In other words, an
operation that happens after another operation in real time may have an
earlier `SystemTime`!

Consequently, comparing two `SystemTime` instances to learn about the
duration between them returns a [`Result`](../../../core/result/result-enum/result-enum.md) instead of an infallible [`Duration`](../../../core/duration-struct/duration-struct.md)
to indicate that this sort of time drift may happen and needs to be handled.

Although a `SystemTime` cannot be directly inspected, the [`UNIX_EPOCH`](unix-epoch.md)
constant is provided in this module as an anchor in time to learn
information about a `SystemTime`. By calculating the duration from this
fixed point in time, a `SystemTime` can be converted to a human-readable time,
or perhaps some other string representation.

The size of a `SystemTime` struct may vary depending on the target operating
system.

A `SystemTime` does not count leap seconds.
`SystemTime::now()`'s behavior around a leap second
is the same as the operating system's wall clock.
The precise behavior near a leap second
(e.g. whether the clock appears to run slow or fast, or stop, or jump)
depends on platform and configuration,
so should not be relied on.

Example:

```rust,no_run
use std::time::{Duration, SystemTime};
use std::thread::sleep;

fn main() {
   let now = SystemTime::now();

   // we sleep for 2 seconds
   sleep(Duration::new(2, 0));
   match now.elapsed() {
       Ok(elapsed) => {
           // it prints '2'
           println!("{}", elapsed.as_secs());
       }
       Err(e) => {
           // the system clock went backwards!
           println!("Great Scott! {e:?}");
       }
   }
}
```

## Platform-specific behavior

The precision of `SystemTime` can depend on the underlying OS-specific time format.
For example, on Windows the time is represented in 100 nanosecond intervals whereas Linux
can represent nanosecond intervals.

The following system calls are [currently](../../io/platform-specific-behavior.md#platform-specific-behavior) being used by `now()` to find out
the current time:

|  Platform |               System call                                            |
|-----------|----------------------------------------------------------------------|
| SGX       | [`insecure_time` usercall](https://edp.fortanix.com/docs/api/fortanix_sgx_abi/struct.Usercalls.html#method.insecure_time). More information on [timekeeping in SGX](https://edp.fortanix.com/docs/concepts/rust-std/#codestdtimecode) |
| UNIX      | [clock_gettime (Realtime Clock)](https://pubs.opengroup.org/onlinepubs/9799919799/functions/clock_getres.html)                                     |
| WASI      | [clock_gettime (Realtime Clock)](https://pubs.opengroup.org/onlinepubs/9799919799/functions/clock_getres.html)                                     |
| Darwin    | [clock_gettime (Realtime Clock)](https://pubs.opengroup.org/onlinepubs/9799919799/functions/clock_getres.html)                                     |
| VXWorks   | [clock_gettime (Realtime Clock)](https://pubs.opengroup.org/onlinepubs/9799919799/functions/clock_getres.html)                                     |
| SOLID     | `SOLID_RTC_ReadTime`                                                 |
| Windows   | [GetSystemTimePreciseAsFileTime](https://docs.microsoft.com/en-us/windows/win32/api/sysinfoapi/nf-sysinfoapi-getsystemtimepreciseasfiletime) / [GetSystemTimeAsFileTime](https://docs.microsoft.com/en-us/windows/win32/api/sysinfoapi/nf-sysinfoapi-getsystemtimeasfiletime)         |

**Disclaimer:** These system calls might change over time.

> Note: mathematical operations like [`add`](adding-and-subtracting-a-duration.md) may panic if the underlying
> structure cannot represent the new point in time.

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/time.rs#L248).
