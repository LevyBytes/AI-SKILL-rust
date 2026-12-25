# `Duration`: whole units with `as_secs`, `as_millis`, `as_micros` and `as_nanos`

## `as_secs`

```rust
#[must_use]
pub const fn as_secs(&self) -> u64
```

`impl Duration`. Stable since 1.3.0; const since 1.32.0.

Returns the number of _whole_ seconds contained by this `Duration`.

The returned value does not include the fractional (nanosecond) part of the
duration, which can be obtained using [`subsec_nanos`](subsec-millis-micros-and-nanos.md#subsec_nanos).

### Examples

```rust
use std::time::Duration;

let duration = Duration::new(5, 730_023_852);
assert_eq!(duration.as_secs(), 5);
```

To determine the total number of seconds represented by the `Duration`
including the fractional part, use [`as_secs_f64`](as-secs-and-as-millis-floats.md#as_secs_f64) or [`as_secs_f32`](as-secs-and-as-millis-floats.md#as_secs_f32)

## `as_millis`

```rust
#[must_use]
pub const fn as_millis(&self) -> u128
```

`impl Duration`. Stable since 1.33.0; const since 1.33.0.

Returns the total number of whole milliseconds contained by this `Duration`.

### Examples

```rust
use std::time::Duration;

let duration = Duration::new(5, 730_023_852);
assert_eq!(duration.as_millis(), 5_730);
```

## `as_micros`

```rust
#[must_use]
pub const fn as_micros(&self) -> u128
```

`impl Duration`. Stable since 1.33.0; const since 1.33.0.

Returns the total number of whole microseconds contained by this `Duration`.

### Examples

```rust
use std::time::Duration;

let duration = Duration::new(5, 730_023_852);
assert_eq!(duration.as_micros(), 5_730_023);
```

## `as_nanos`

```rust
#[must_use]
pub const fn as_nanos(&self) -> u128
```

`impl Duration`. Stable since 1.33.0; const since 1.33.0.

Returns the total number of nanoseconds contained by this `Duration`.

### Examples

```rust
use std::time::Duration;

let duration = Duration::new(5, 730_023_852);
assert_eq!(duration.as_nanos(), 5_730_023_852);
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L594).
