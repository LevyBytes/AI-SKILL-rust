# `Duration`: `div_duration_f64`, `div_duration_f32`, `div_duration_floor` and `div_duration_ceil`

## `div_duration_f64`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn div_duration_f64(self, rhs: Duration) -> f64
```

`impl Duration`. Stable since 1.80.0; const since 1.83.0.

Divides `Duration` by `Duration` and returns `f64`.

### Examples

```rust
use std::time::Duration;

let dur1 = Duration::new(2, 700_000_000);
let dur2 = Duration::new(5, 400_000_000);
assert_eq!(dur1.div_duration_f64(dur2), 0.5);
```

## `div_duration_f32`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn div_duration_f32(self, rhs: Duration) -> f32
```

`impl Duration`. Stable since 1.80.0; const since 1.83.0.

Divides `Duration` by `Duration` and returns `f32`.

### Examples

```rust
use std::time::Duration;

let dur1 = Duration::new(2, 700_000_000);
let dur2 = Duration::new(5, 400_000_000);
assert_eq!(dur1.div_duration_f32(dur2), 0.5);
```

## `div_duration_floor`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn div_duration_floor(self, rhs: Duration) -> u128
```

`impl Duration`. Nightly-only: `duration_integer_division`.

Divides `Duration` by `Duration` and returns `u128`, rounding the result towards zero.

### Examples

```rust
#![feature(duration_integer_division)]
use std::time::Duration;

let dur = Duration::new(2, 0);
assert_eq!(dur.div_duration_floor(Duration::new(1, 000_000_001)), 1);
assert_eq!(dur.div_duration_floor(Duration::new(1, 000_000_000)), 2);
assert_eq!(dur.div_duration_floor(Duration::new(0, 999_999_999)), 2);
```

## `div_duration_ceil`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn div_duration_ceil(self, rhs: Duration) -> u128
```

`impl Duration`. Nightly-only: `duration_integer_division`.

Divides `Duration` by `Duration` and returns `u128`, rounding the result towards positive infinity.

### Examples

```rust
#![feature(duration_integer_division)]
use std::time::Duration;

let dur = Duration::new(2, 0);
assert_eq!(dur.div_duration_ceil(Duration::new(1, 000_000_001)), 2);
assert_eq!(dur.div_duration_ceil(Duration::new(1, 000_000_000)), 2);
assert_eq!(dur.div_duration_ceil(Duration::new(0, 999_999_999)), 3);
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L1268).
