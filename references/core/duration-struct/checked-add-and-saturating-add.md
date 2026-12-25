# `Duration`: `checked_add` and `saturating_add`

## `checked_add`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_add(self, rhs: Duration) -> Option<Duration>
```

`impl Duration`. Stable since 1.16.0; const since 1.58.0.

Checked `Duration` addition. Computes `self + other`, returning [`None`](../option/option-enum/option-enum.md)
if overflow occurred.

### Examples

```rust
use std::time::Duration;

assert_eq!(Duration::new(0, 0).checked_add(Duration::new(0, 1)), Some(Duration::new(0, 1)));
assert_eq!(Duration::new(1, 0).checked_add(Duration::new(u64::MAX, 0)), None);
```

## `saturating_add`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn saturating_add(self, rhs: Duration) -> Duration
```

`impl Duration`. Stable since 1.53.0; const since 1.58.0.

Saturating `Duration` addition. Computes `self + other`, returning [`Duration::MAX`](max.md)
if overflow occurred.

### Examples

```rust
use std::time::Duration;

assert_eq!(Duration::new(0, 0).saturating_add(Duration::new(0, 1)), Duration::new(0, 1));
assert_eq!(Duration::new(1, 0).saturating_add(Duration::new(u64::MAX, 0)), Duration::MAX);
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L758).
