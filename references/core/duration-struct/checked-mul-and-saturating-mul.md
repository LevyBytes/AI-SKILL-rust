# `Duration`: `checked_mul` and `saturating_mul`

## `checked_mul`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_mul(self, rhs: u32) -> Option<Duration>
```

`impl Duration`. Stable since 1.16.0; const since 1.58.0.

Checked `Duration` multiplication. Computes `self * other`, returning
[`None`](../option/option-enum/option-enum.md) if overflow occurred.

### Examples

```rust
use std::time::Duration;

assert_eq!(Duration::new(0, 500_000_001).checked_mul(2), Some(Duration::new(1, 2)));
assert_eq!(Duration::new(u64::MAX - 1, 0).checked_mul(2), None);
```

## `saturating_mul`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn saturating_mul(self, rhs: u32) -> Duration
```

`impl Duration`. Stable since 1.53.0; const since 1.58.0.

Saturating `Duration` multiplication. Computes `self * other`, returning
[`Duration::MAX`](max.md) if overflow occurred.

### Examples

```rust
use std::time::Duration;

assert_eq!(Duration::new(0, 500_000_001).saturating_mul(2), Duration::new(1, 2));
assert_eq!(Duration::new(u64::MAX - 1, 0).saturating_mul(2), Duration::MAX);
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L870).
