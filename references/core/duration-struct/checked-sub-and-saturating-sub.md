# `Duration`: `checked_sub` and `saturating_sub`

## `checked_sub`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_sub(self, rhs: Duration) -> Option<Duration>
```

`impl Duration`. Stable since 1.16.0; const since 1.58.0.

Checked `Duration` subtraction. Computes `self - other`, returning [`None`](../option/option-enum/option-enum.md)
if the result would be negative or if overflow occurred.

### Examples

```rust
use std::time::Duration;

assert_eq!(Duration::new(0, 1).checked_sub(Duration::new(0, 0)), Some(Duration::new(0, 1)));
assert_eq!(Duration::new(0, 0).checked_sub(Duration::new(0, 1)), None);
```

## `saturating_sub`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn saturating_sub(self, rhs: Duration) -> Duration
```

`impl Duration`. Stable since 1.53.0; const since 1.58.0.

Saturating `Duration` subtraction. Computes `self - other`, returning [`Duration::ZERO`](zero-and-is-zero.md#zero)
if the result would be negative or if overflow occurred.

### Examples

```rust
use std::time::Duration;

assert_eq!(Duration::new(0, 1).saturating_sub(Duration::new(0, 0)), Duration::new(0, 1));
assert_eq!(Duration::new(0, 0).saturating_sub(Duration::new(0, 1)), Duration::ZERO);
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L814).
