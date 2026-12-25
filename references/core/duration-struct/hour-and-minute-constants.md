# `Duration`: `HOUR` and `MINUTE`

## `HOUR`

```rust
pub const HOUR: Duration
```

`impl Duration`. Nightly-only: `duration_constants`.

The duration of one hour.

For this constant, one hour is defined as 60 minutes, or 3,600 seconds.

### Examples

```rust
#![feature(duration_constants)]
use std::time::Duration;

let hour = Duration::HOUR;

assert_eq!(hour, Duration::from_hours(1));
assert_eq!(hour.as_secs(), 3600);
assert_eq!(hour.subsec_nanos(), 0);
```

## `MINUTE`

```rust
pub const MINUTE: Duration
```

`impl Duration`. Nightly-only: `duration_constants`.

The duration of one minute.

For this constant, one minute is defined as 60 seconds.

### Examples

```rust
#![feature(duration_constants)]
use std::time::Duration;

let minute = Duration::MINUTE;

assert_eq!(minute, Duration::from_mins(1));
assert_eq!(minute.as_secs(), 60);
assert_eq!(minute.subsec_nanos(), 0);
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L198).
