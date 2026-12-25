# `Duration`: `abs_diff`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn abs_diff(self, other: Duration) -> Duration
```

`impl Duration`. Stable since 1.81.0; const since 1.81.0.

Computes the absolute difference between `self` and `other`.

## Examples

```rust
use std::time::Duration;

assert_eq!(Duration::new(100, 0).abs_diff(Duration::new(80, 0)), Duration::new(20, 0));
assert_eq!(Duration::new(100, 400_000_000).abs_diff(Duration::new(110, 0)), Duration::new(9, 600_000_000));
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L738).
