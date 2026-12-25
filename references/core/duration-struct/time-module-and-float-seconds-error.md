# `core::time` module and `TryFromFloatSecsError`

## `time` module

Module `core::time`. Stable since 1.25.0.

Temporal quantification.

### Examples:

There are multiple ways to create a new [`Duration`](duration-struct.md):

```rust
# use std::time::Duration;
let five_seconds = Duration::from_secs(5);
assert_eq!(five_seconds, Duration::from_millis(5_000));
assert_eq!(five_seconds, Duration::from_micros(5_000_000));
assert_eq!(five_seconds, Duration::from_nanos(5_000_000_000));

let ten_seconds = Duration::from_secs(10);
let seven_nanos = Duration::from_nanos(7);
let total = ten_seconds + seven_nanos;
assert_eq!(total, Duration::new(10, 7));
```

## `TryFromFloatSecsError` struct

```rust
pub struct TryFromFloatSecsError { /* private fields */ }
```

`std::time::TryFromFloatSecsError`, also `core::time::TryFromFloatSecsError`. Stable since 1.66.0.

An error which can be returned when converting a floating-point value of seconds
into a [`Duration`](duration-struct.md).

This error is used as the error type for [`Duration::try_from_secs_f32`](from-secs-f32-and-try-from-secs-f32.md#try_from_secs_f32) and
[`Duration::try_from_secs_f64`](from-secs-f64-and-try-from-secs-f64.md#try_from_secs_f64).

### Example

```rust
use std::time::Duration;

if let Err(e) = Duration::try_from_secs_f32(-1.0) {
    println!("Failed conversion to Duration: {e}");
}
```

### Trait implementations

```rust
impl Error for TryFromFloatSecsError
impl Debug for TryFromFloatSecsError
impl Clone for TryFromFloatSecsError
impl StructuralPartialEq for TryFromFloatSecsError
impl PartialEq for TryFromFloatSecsError
impl Eq for TryFromFloatSecsError
impl Display for TryFromFloatSecsError
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs).
