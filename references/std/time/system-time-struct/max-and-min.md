# `SystemTime`: `MAX` and `MIN`

## `MAX`

```rust
pub const MAX: SystemTime
```

`impl SystemTime`. Nightly-only: `time_systemtime_limits`.

Represents the maximum value representable by [`SystemTime`](system-time-struct.md) on this platform.

This value differs a lot between platforms, but it is always the case
that any positive addition of a [`Duration`](../../../core/duration-struct/duration-struct.md), whose value is greater
than or equal to the time precision of the operating system, to
[`SystemTime::MAX`](#max) will fail.

### Examples

```rust,no_run
#![feature(time_systemtime_limits)]
use std::time::{Duration, SystemTime};

// Adding zero will change nothing.
assert_eq!(SystemTime::MAX.checked_add(Duration::ZERO), Some(SystemTime::MAX));

// But adding just one second will already fail ...
//
// Keep in mind that this in fact may succeed, if the Duration is
// smaller than the time precision of the operating system, which
// happens to be 1ns on most operating systems, with Windows being the
// notable exception by using 100ns, hence why this example uses 1s.
assert_eq!(SystemTime::MAX.checked_add(Duration::new(1, 0)), None);

// Utilize this for saturating arithmetic to improve error handling.
// In this case, we will use a certificate with a timestamp in the
// future as a practical example.
let configured_offset = Duration::from_secs(60 * 60 * 24);
let valid_after =
    SystemTime::now()
        .checked_add(configured_offset)
        .unwrap_or(SystemTime::MAX);
```

## `MIN`

```rust
pub const MIN: SystemTime
```

`impl SystemTime`. Nightly-only: `time_systemtime_limits`.

Represents the minimum value representable by [`SystemTime`](system-time-struct.md) on this platform.

This value differs a lot between platforms, but it is always the case
that any positive subtraction of a [`Duration`](../../../core/duration-struct/duration-struct.md) from, whose value is
greater than or equal to the time precision of the operating system, to
[`SystemTime::MIN`](#min) will fail.

Depending on the platform, this may be either less than or equal to
[`SystemTime::UNIX_EPOCH`](unix-epoch.md), depending on whether the operating system
supports the representation of timestamps before the Unix epoch or not.
However, it is always guaranteed that a [`SystemTime::UNIX_EPOCH`](unix-epoch.md) fits
between a [`SystemTime::MIN`](#min) and [`SystemTime::MAX`](#max).

### Examples

```rust
#![feature(time_systemtime_limits)]
use std::time::{Duration, SystemTime};

// Subtracting zero will change nothing.
assert_eq!(SystemTime::MIN.checked_sub(Duration::ZERO), Some(SystemTime::MIN));

// But subtracting just one second will already fail.
//
// Keep in mind that this in fact may succeed, if the Duration is
// smaller than the time precision of the operating system, which
// happens to be 1ns on most operating systems, with Windows being the
// notable exception by using 100ns, hence why this example uses 1s.
assert_eq!(SystemTime::MIN.checked_sub(Duration::new(1, 0)), None);

// Utilize this for saturating arithmetic to improve error handling.
// In this case, we will use a cache expiry as a practical example.
let configured_expiry = Duration::from_secs(60 * 3);
let expiry_threshold =
    SystemTime::now()
        .checked_sub(configured_expiry)
        .unwrap_or(SystemTime::MIN);
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/time.rs#L547).
