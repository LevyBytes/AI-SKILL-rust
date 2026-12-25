# `Duration`: `SECOND`, `MILLISECOND`, `MICROSECOND` and `NANOSECOND`

## `SECOND`

```rust
pub const SECOND: Duration
```

`impl Duration`. Nightly-only: `duration_constants`.

The duration of one second.

### Examples

```rust
#![feature(duration_constants)]
use std::time::Duration;

assert_eq!(Duration::SECOND, Duration::from_secs(1));
```

## `MILLISECOND`

```rust
pub const MILLISECOND: Duration
```

`impl Duration`. Nightly-only: `duration_constants`.

The duration of one millisecond.

### Examples

```rust
#![feature(duration_constants)]
use std::time::Duration;

assert_eq!(Duration::MILLISECOND, Duration::from_millis(1));
```

## `MICROSECOND`

```rust
pub const MICROSECOND: Duration
```

`impl Duration`. Nightly-only: `duration_constants`.

The duration of one microsecond.

### Examples

```rust
#![feature(duration_constants)]
use std::time::Duration;

assert_eq!(Duration::MICROSECOND, Duration::from_micros(1));
```

## `NANOSECOND`

```rust
pub const NANOSECOND: Duration
```

`impl Duration`. Nightly-only: `duration_constants`.

The duration of one nanosecond.

### Examples

```rust
#![feature(duration_constants)]
use std::time::Duration;

assert_eq!(Duration::NANOSECOND, Duration::from_nanos(1));
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L98).
