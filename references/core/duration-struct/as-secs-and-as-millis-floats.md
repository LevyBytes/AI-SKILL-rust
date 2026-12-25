# `Duration`: `as_secs_f64`, `as_secs_f32`, `as_millis_f64` and `as_millis_f32`

## `as_secs_f64`

```rust
#[must_use]
pub const fn as_secs_f64(&self) -> f64
```

`impl Duration`. Stable since 1.38.0; const since 1.83.0.

Returns the number of seconds contained by this `Duration` as `f64`.

The returned value includes the fractional (nanosecond) part of the duration.

### Examples

```rust
use std::time::Duration;

let dur = Duration::new(2, 700_000_000);
assert_eq!(dur.as_secs_f64(), 2.7);
```

## `as_secs_f32`

```rust
#[must_use]
pub const fn as_secs_f32(&self) -> f32
```

`impl Duration`. Stable since 1.38.0; const since 1.83.0.

Returns the number of seconds contained by this `Duration` as `f32`.

The returned value includes the fractional (nanosecond) part of the duration.

### Examples

```rust
use std::time::Duration;

let dur = Duration::new(2, 700_000_000);
assert_eq!(dur.as_secs_f32(), 2.7);
```

## `as_millis_f64`

```rust
#[must_use]
pub const fn as_millis_f64(&self) -> f64
```

`impl Duration`. Nightly-only: `duration_millis_float`.

Returns the number of milliseconds contained by this `Duration` as `f64`.

The returned value includes the fractional (nanosecond) part of the duration.

### Examples

```rust
#![feature(duration_millis_float)]
use std::time::Duration;

let dur = Duration::new(2, 345_678_000);
assert_eq!(dur.as_millis_f64(), 2_345.678);
```

## `as_millis_f32`

```rust
#[must_use]
pub const fn as_millis_f32(&self) -> f32
```

`impl Duration`. Nightly-only: `duration_millis_float`.

Returns the number of milliseconds contained by this `Duration` as `f32`.

The returned value includes the fractional (nanosecond) part of the duration.

### Examples

```rust
#![feature(duration_millis_float)]
use std::time::Duration;

let dur = Duration::new(2, 345_678_000);
assert_eq!(dur.as_millis_f32(), 2_345.678);
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L954).
