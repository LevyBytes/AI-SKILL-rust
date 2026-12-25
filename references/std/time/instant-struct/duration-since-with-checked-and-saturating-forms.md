# `Instant`: `duration_since`, `checked_duration_since` and `saturating_duration_since`

## `duration_since`

```rust
#[must_use]
pub fn duration_since(&self, earlier: Instant) -> Duration
```

`impl Instant`. Stable since 1.8.0.

Returns the amount of time elapsed from another instant to this one,
or zero duration if that instant is later than this one.

### Panics

Previous Rust versions panicked when `earlier` was later than `self`. Currently this
method saturates. Future versions may reintroduce the panic in some circumstances.
See [Monotonicity](os-specific-behaviors-and-system-calls.md#monotonicity).

### Examples

```rust,no_run
use std::time::{Duration, Instant};
use std::thread::sleep;

let now = Instant::now();
sleep(Duration::new(1, 0));
let new_now = Instant::now();
println!("{:?}", new_now.duration_since(now));
println!("{:?}", now.duration_since(new_now)); // 0ns
```

## `checked_duration_since`

```rust
#[must_use]
pub fn checked_duration_since(&self, earlier: Instant) -> Option<Duration>
```

`impl Instant`. Stable since 1.39.0.

Returns the amount of time elapsed from another instant to this one,
or None if that instant is later than this one.

Due to [monotonicity bugs](os-specific-behaviors-and-system-calls.md#monotonicity), even under correct logical ordering of the passed `Instant`s,
this method can return `None`.

### Examples

```rust,no_run
use std::time::{Duration, Instant};
use std::thread::sleep;

let now = Instant::now();
sleep(Duration::new(1, 0));
let new_now = Instant::now();
println!("{:?}", new_now.checked_duration_since(now));
println!("{:?}", now.checked_duration_since(new_now)); // None
```

## `saturating_duration_since`

```rust
#[must_use]
pub fn saturating_duration_since(&self, earlier: Instant) -> Duration
```

`impl Instant`. Stable since 1.39.0.

Returns the amount of time elapsed from another instant to this one,
or zero duration if that instant is later than this one.

### Examples

```rust,no_run
use std::time::{Duration, Instant};
use std::thread::sleep;

let now = Instant::now();
sleep(Duration::new(1, 0));
let new_now = Instant::now();
println!("{:?}", new_now.saturating_duration_since(now));
println!("{:?}", now.saturating_duration_since(new_now)); // 0ns
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/time.rs#L314).
