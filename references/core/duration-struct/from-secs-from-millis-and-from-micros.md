# `Duration`: `from_secs`, `from_millis` and `from_micros`

## `from_secs`

```rust
#[must_use]
pub const fn from_secs(secs: u64) -> Duration
```

`impl Duration`. Stable since 1.3.0; const since 1.32.0.

Creates a new `Duration` from the specified number of whole seconds.

### Examples

```rust
use std::time::Duration;

let duration = Duration::from_secs(5);

assert_eq!(5, duration.as_secs());
assert_eq!(0, duration.subsec_nanos());
```

## `from_millis`

```rust
#[must_use]
pub const fn from_millis(millis: u64) -> Duration
```

`impl Duration`. Stable since 1.3.0; const since 1.32.0.

Creates a new `Duration` from the specified number of milliseconds.

### Examples

```rust
use std::time::Duration;

let duration = Duration::from_millis(2_569);

assert_eq!(2, duration.as_secs());
assert_eq!(569_000_000, duration.subsec_nanos());
```

## `from_micros`

```rust
#[must_use]
pub const fn from_micros(micros: u64) -> Duration
```

`impl Duration`. Stable since 1.27.0; const since 1.32.0.

Creates a new `Duration` from the specified number of microseconds.

### Examples

```rust
use std::time::Duration;

let duration = Duration::from_micros(1_000_002);

assert_eq!(1, duration.as_secs());
assert_eq!(2_000, duration.subsec_nanos());
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L304).
