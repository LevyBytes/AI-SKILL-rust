# `Duration`: `checked_div`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_div(self, rhs: u32) -> Option<Duration>
```

`impl Duration`. Stable since 1.16.0; const since 1.58.0.

Checked `Duration` division. Computes `self / other`, returning [`None`](../option/option-enum/option-enum.md)
if `other == 0`.

## Examples

```rust
use std::time::Duration;

assert_eq!(Duration::new(2, 0).checked_div(2), Some(Duration::new(1, 0)));
assert_eq!(Duration::new(1, 0).checked_div(2), Some(Duration::new(0, 500_000_000)));
assert_eq!(Duration::new(2, 0).checked_div(0), None);
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L925).
