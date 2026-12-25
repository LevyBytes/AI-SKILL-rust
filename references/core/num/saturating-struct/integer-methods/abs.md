# `Saturating` signed integers: `abs`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn abs(self) -> Saturating<i64>
```

`impl Saturating<i64>`. Stable since 1.74.0; const since 1.74.0.

Saturating absolute value. Computes `self.abs()`, returning `MAX` if `self == MIN`
instead of overflowing.

## Examples

```rust
use std::num::Saturating;

assert_eq!(Saturating(100i64).abs(), Saturating(100));
assert_eq!(Saturating(-100i64).abs(), Saturating(100));
assert_eq!(Saturating(i64::MIN).abs(), Saturating((i64::MIN + 1).abs()));
assert_eq!(Saturating(i64::MIN).abs(), Saturating(i64::MIN.saturating_abs()));
assert_eq!(Saturating(i64::MIN).abs(), Saturating(i64::MAX));
```

Source: [`saturating.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/saturating.rs#L1017).
