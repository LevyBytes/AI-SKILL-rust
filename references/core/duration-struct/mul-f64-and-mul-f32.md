# `Duration`: scaling with `mul_f64` and `mul_f32`

## `mul_f64`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub fn mul_f64(self, rhs: f64) -> Duration
```

`impl Duration`. Stable since 1.38.0.

Multiplies `Duration` by `f64`.

### Panics

This method will panic if result is negative, overflows `Duration` or not finite.

### Examples

```rust
use std::time::Duration;

let dur = Duration::new(2, 700_000_000);
assert_eq!(dur.mul_f64(3.14), Duration::new(8, 478_000_000));
assert_eq!(dur.mul_f64(3.14e5), Duration::new(847_800, 0));
```

Note that `f64` does not have enough bits ([`f64::MANTISSA_DIGITS`](../primitive-types/float-types/constants/radix-and-bits-and-mantissa-digits.md#mantissa_digits)) to represent the full
range of possible `Duration` with nanosecond precision, so rounding may occur even for
trivial operations like multiplying by 1.

```rust
# #![feature(float_exact_integer_constants)]
use std::time::Duration;

// This is about 14.9 weeks, remaining precise to the nanosecond:
let weeks = Duration::from_nanos(f64::MAX_EXACT_INTEGER as u64);
assert_eq!(weeks, weeks.mul_f64(1.0));

// A larger value incurs rounding in the floating-point operation:
let weeks = Duration::from_nanos(u64::MAX);
assert_ne!(weeks, weeks.mul_f64(1.0));

// This is over 285 million years, remaining precise to the second:
let years = Duration::from_secs(f64::MAX_EXACT_INTEGER as u64);
assert_eq!(years, years.mul_f64(1.0));

// And again larger values incur rounding:
let years = Duration::from_secs(u64::MAX / 2);
assert_ne!(years, years.mul_f64(1.0));
```

```rust,should_panic
# use std::time::Duration;
// In the extreme, rounding can even overflow `Duration`, which panics.
let _ = Duration::from_secs(u64::MAX).mul_f64(1.0);
```

## `mul_f32`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub fn mul_f32(self, rhs: f32) -> Duration
```

`impl Duration`. Stable since 1.38.0.

Multiplies `Duration` by `f32`.

Since the significand of `f32` is quite limited compared to the range of `Duration`
-- only about 16.8ms of exact nanosecond precision -- this method currently forwards
to [`mul_f64`](#mul_f64) for greater accuracy.

### Panics

This method will panic if result is negative, overflows `Duration` or not finite.

### Examples

```rust
use std::time::Duration;

let dur = Duration::new(2, 700_000_000);
// Note that this `3.14_f32` argument already has more floating-point
// representation error than a direct `3.14_f64` would, so the result
// is slightly different from the ideal 8.478s.
assert_eq!(dur.mul_f32(3.14), Duration::new(8, 478_000_283));
assert_eq!(dur.mul_f32(3.14e5), Duration::new(847_800, 0));
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L1140).
