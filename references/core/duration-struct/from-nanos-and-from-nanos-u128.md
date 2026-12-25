# `Duration`: `from_nanos` and `from_nanos_u128`

## `from_nanos`

```rust
#[must_use]
pub const fn from_nanos(nanos: u64) -> Duration
```

`impl Duration`. Stable since 1.27.0; const since 1.32.0.

Creates a new `Duration` from the specified number of nanoseconds.

Note: Using this on the return value of `as_nanos()` might cause unexpected behavior:
`as_nanos()` returns a u128, and can return values that do not fit in u64, e.g. 585 years.
Instead, consider using the pattern `Duration::new(d.as_secs(), d.subsec_nanos())`
if you cannot copy/clone the Duration directly.

### Examples

```rust
use std::time::Duration;

let duration = Duration::from_nanos(1_000_000_123);

assert_eq!(1, duration.as_secs());
assert_eq!(123, duration.subsec_nanos());
```

## `from_nanos_u128`

```rust
#[must_use]
pub const fn from_nanos_u128(nanos: u128) -> Duration
```

`impl Duration`. Stable since 1.93.0; const since 1.93.0.

Creates a new `Duration` from the specified number of nanoseconds.

### Panics

Panics if the given number of nanoseconds is greater than [`Duration::MAX`](max.md).

### Examples

```rust
use std::time::Duration;

let nanos = 10_u128.pow(24) + 321;
let duration = Duration::from_nanos_u128(nanos);

assert_eq!(10_u64.pow(15), duration.as_secs());
assert_eq!(321, duration.subsec_nanos());
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L381).
