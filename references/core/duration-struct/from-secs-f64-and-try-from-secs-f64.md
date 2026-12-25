# `Duration`: `from_secs_f64` and `try_from_secs_f64`

## `from_secs_f64`

```rust
#[must_use]
pub fn from_secs_f64(secs: f64) -> Duration
```

`impl Duration`. Stable since 1.38.0.

Creates a new `Duration` from the specified number of seconds represented
as `f64`.

### Panics

This constructor will panic if `secs` is negative, overflows `Duration` or not finite.

### Examples

```rust
use std::time::Duration;

let res = Duration::from_secs_f64(0.0);
assert_eq!(res, Duration::new(0, 0));
let res = Duration::from_secs_f64(1e-20);
assert_eq!(res, Duration::new(0, 0));
let res = Duration::from_secs_f64(4.2e-7);
assert_eq!(res, Duration::new(0, 420));
let res = Duration::from_secs_f64(2.7);
assert_eq!(res, Duration::new(2, 700_000_000));
let res = Duration::from_secs_f64(3e10);
assert_eq!(res, Duration::new(30_000_000_000, 0));
// subnormal float
let res = Duration::from_secs_f64(f64::from_bits(1));
assert_eq!(res, Duration::new(0, 0));
// conversion uses rounding
let res = Duration::from_secs_f64(0.999e-9);
assert_eq!(res, Duration::new(0, 1));
```

## `try_from_secs_f64`

```rust
pub fn try_from_secs_f64(secs: f64) -> Result<Duration, TryFromFloatSecsError>
```

`impl Duration`. Stable since 1.66.0.

The checked version of [`from_secs_f64`](#from_secs_f64).

This constructor will return an `Err` if `secs` is negative, overflows `Duration` or not finite.

### Examples

The full example is in [from-secs-f64-and-try-from-secs-f64-example.rs](../../../assets/core/from-secs-f64-and-try-from-secs-f64-example.rs), 54 lines.

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L1047).
