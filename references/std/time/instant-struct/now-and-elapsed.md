# `Instant`: `now` and `elapsed`

## `now`

```rust
#[must_use]
pub fn now() -> Instant
```

`impl Instant`. Stable since 1.8.0.

Returns an instant corresponding to "now".

### Examples

```rust
use std::time::Instant;

let now = Instant::now();
```

## `elapsed`

```rust
#[must_use]
pub fn elapsed(&self) -> Duration
```

`impl Instant`. Stable since 1.8.0.

Returns the amount of time elapsed since this instant.

### Panics

Previous Rust versions panicked when the current time was earlier than self. Currently this
method returns a Duration of zero in that case. Future versions may reintroduce the panic.
See [Monotonicity](os-specific-behaviors-and-system-calls.md#monotonicity).

### Examples

```rust,no_run
use std::thread::sleep;
use std::time::{Duration, Instant};

let instant = Instant::now();
let three_secs = Duration::from_secs(3);
sleep(three_secs);
assert!(instant.elapsed() >= three_secs);
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/time.rs#L285).
