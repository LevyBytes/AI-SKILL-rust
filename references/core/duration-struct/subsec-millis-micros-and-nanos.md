# `Duration`: `subsec_millis`, `subsec_micros` and `subsec_nanos`

## `subsec_millis`

```rust
#[must_use]
pub const fn subsec_millis(&self) -> u32
```

`impl Duration`. Stable since 1.27.0; const since 1.32.0.

Returns the fractional part of this `Duration`, in whole milliseconds.

This method does **not** return the length of the duration when
represented by milliseconds. The returned number always represents a
fractional portion of a second (i.e., it is less than one thousand).

### Examples

```rust
use std::time::Duration;

let duration = Duration::from_millis(5_432);
assert_eq!(duration.as_secs(), 5);
assert_eq!(duration.subsec_millis(), 432);
```

## `subsec_micros`

```rust
#[must_use]
pub const fn subsec_micros(&self) -> u32
```

`impl Duration`. Stable since 1.27.0; const since 1.32.0.

Returns the fractional part of this `Duration`, in whole microseconds.

This method does **not** return the length of the duration when
represented by microseconds. The returned number always represents a
fractional portion of a second (i.e., it is less than one million).

### Examples

```rust
use std::time::Duration;

let duration = Duration::from_micros(1_234_567);
assert_eq!(duration.as_secs(), 1);
assert_eq!(duration.subsec_micros(), 234_567);
```

## `subsec_nanos`

```rust
#[must_use]
pub const fn subsec_nanos(&self) -> u32
```

`impl Duration`. Stable since 1.3.0; const since 1.32.0.

Returns the fractional part of this `Duration`, in nanoseconds.

This method does **not** return the length of the duration when
represented by nanoseconds. The returned number always represents a
fractional portion of a second (i.e., it is less than one billion).

### Examples

```rust
use std::time::Duration;

let duration = Duration::from_millis(5_010);
assert_eq!(duration.as_secs(), 5);
assert_eq!(duration.subsec_nanos(), 10_000_000);
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L617).
