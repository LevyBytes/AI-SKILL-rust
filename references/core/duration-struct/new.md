# `Duration`: `new`

```rust
#[must_use]
pub const fn new(secs: u64, nanos: u32) -> Duration
```

`impl Duration`. Stable since 1.3.0; const since 1.58.0.

Creates a new `Duration` from the specified number of whole seconds and
additional nanoseconds.

If the number of nanoseconds is greater than 1 billion (the number of
nanoseconds in a second), then it will carry over into the seconds provided.

## Panics

This constructor will panic if the carry from the nanoseconds overflows
the seconds counter.

## Examples

```rust
use std::time::Duration;

let five_seconds = Duration::new(5, 0);
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L274).
