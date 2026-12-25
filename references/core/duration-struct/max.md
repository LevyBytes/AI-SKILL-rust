# `Duration`: `MAX`

```rust
pub const MAX: Duration
```

`impl Duration`. Stable since 1.53.0.

The maximum duration.

May vary by platform as necessary. Must be able to contain the difference between
two instances of [`Instant`](../../std/time/instant-struct/instant-struct.md) or two instances of [`SystemTime`](../../std/time/system-time-struct/system-time-struct.md).
This constraint gives it a value of about 584,942,417,355 years in practice,
which is currently used on all platforms.

## Examples

```rust
use std::time::Duration;

assert_eq!(Duration::MAX, Duration::new(u64::MAX, 1_000_000_000 - 1));
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L250).
