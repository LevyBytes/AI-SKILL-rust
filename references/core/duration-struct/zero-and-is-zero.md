# `Duration`: `ZERO` and `is_zero`

## `ZERO`

```rust
pub const ZERO: Duration
```

`impl Duration`. Stable since 1.53.0.

A duration of zero time.

### Examples

```rust
use std::time::Duration;

let duration = Duration::ZERO;
assert!(duration.is_zero());
assert_eq!(duration.as_nanos(), 0);
```

## `is_zero`

```rust
#[must_use]
pub const fn is_zero(&self) -> bool
```

`impl Duration`. Stable since 1.53.0; const since 1.53.0.

Returns true if this `Duration` spans no time.

### Examples

```rust
use std::time::Duration;

assert!(Duration::ZERO.is_zero());
assert!(Duration::new(0, 0).is_zero());
assert!(Duration::from_nanos(0).is_zero());
assert!(Duration::from_secs(0).is_zero());

assert!(!Duration::new(1, 1).is_zero());
assert!(!Duration::from_nanos(1).is_zero());
assert!(!Duration::from_secs(1).is_zero());
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L231).
