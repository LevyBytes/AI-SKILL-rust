# `Duration`: `WEEK` and `DAY`

## `WEEK`

```rust
pub const WEEK: Duration
```

`impl Duration`. Nightly-only: `duration_constants`.

The duration of one week.

For this constant, one week is defined as 7 days, or 604,800 seconds.

### Examples

```rust
#![feature(duration_constants)]
#![feature(duration_constructors)]
use std::time::Duration;

let week = Duration::WEEK;

assert_eq!(week, Duration::from_weeks(1));
assert_eq!(week.as_secs(), 604_800);
assert_eq!(week.subsec_nanos(), 0);
```

## `DAY`

```rust
pub const DAY: Duration
```

`impl Duration`. Nightly-only: `duration_constants`.

The duration of one day.

For this constant, one day is defined as 24 hours, or 86,400 seconds.

### Examples

```rust
#![feature(duration_constants)]
#![feature(duration_constructors)]
use std::time::Duration;

let day = Duration::DAY;

assert_eq!(day, Duration::from_days(1));
assert_eq!(day.as_secs(), 86400);
assert_eq!(day.subsec_nanos(), 0);
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L158).
