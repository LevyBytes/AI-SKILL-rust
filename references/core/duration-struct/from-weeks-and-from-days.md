# `Duration`: `from_weeks` and `from_days`

## `from_weeks`

```rust
#[must_use]
pub const fn from_weeks(weeks: u64) -> Duration
```

`impl Duration`. Nightly-only: `duration_constructors`.

Creates a new `Duration` from the specified number of weeks.

For this function, one week is defined as 7 days, or 604,800 seconds.

### Panics

Panics if the given number of weeks overflows the `Duration` size.

### Examples

```rust
#![feature(duration_constructors)]
use std::time::Duration;

let duration = Duration::from_weeks(4);

assert_eq!(4 * 7 * 24 * 60 * 60, duration.as_secs());
assert_eq!(0, duration.subsec_nanos());
```

## `from_days`

```rust
#[must_use]
pub const fn from_days(days: u64) -> Duration
```

`impl Duration`. Nightly-only: `duration_constructors`.

Creates a new `Duration` from the specified number of days.

For this function, one day is defined as 24 hours, or 86,400 seconds.

### Panics

Panics if the given number of days overflows the `Duration` size.

### Examples

```rust
#![feature(duration_constructors)]
use std::time::Duration;

let duration = Duration::from_days(7);

assert_eq!(7 * 24 * 60 * 60, duration.as_secs());
assert_eq!(0, duration.subsec_nanos());
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L448).
