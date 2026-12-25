# `Duration`: `from_hours` and `from_mins`

## `from_hours`

```rust
#[must_use]
pub const fn from_hours(hours: u64) -> Duration
```

`impl Duration`. Stable since 1.91.0; const since 1.91.0.

Creates a new `Duration` from the specified number of hours.

For this function, one hour is defined as 60 minutes, or 3,600 seconds.

### Panics

Panics if the given number of hours overflows the `Duration` size.

### Examples

```rust
use std::time::Duration;

let duration = Duration::from_hours(6);

assert_eq!(6 * 60 * 60, duration.as_secs());
assert_eq!(0, duration.subsec_nanos());
```

## `from_mins`

```rust
#[must_use]
pub const fn from_mins(mins: u64) -> Duration
```

`impl Duration`. Stable since 1.91.0; const since 1.91.0.

Creates a new `Duration` from the specified number of minutes.

For this function, one minute is defined as 60 seconds.

### Panics

Panics if the given number of minutes overflows the `Duration` size.

### Examples

```rust
use std::time::Duration;

let duration = Duration::from_mins(10);

assert_eq!(10 * 60, duration.as_secs());
assert_eq!(0, duration.subsec_nanos());
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L508).
