# Float types: `clamp_magnitude`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

```rust
#[must_use = "this returns the clamped value and does not modify the original"]
pub fn clamp_magnitude(self, limit: f64) -> f64
```

`impl f64`. Nightly-only: `clamp_magnitude`.

Clamps this number to a symmetric range centered around zero.

The method clamps the number's magnitude (absolute value) to be at most `limit`.

This is functionally equivalent to `self.clamp(-limit, limit)`, but is more
explicit about the intent.

## Panics

Panics if `limit` is negative or NaN, as this indicates a logic error.

## Examples

For `f32` and `f64`:

```rust
#![feature(clamp_magnitude)]
assert_eq!(5.0f64.clamp_magnitude(3.0), 3.0);
assert_eq!((-5.0f64).clamp_magnitude(3.0), -3.0);
assert_eq!(2.0f64.clamp_magnitude(3.0), 2.0);
assert_eq!((-2.0f64).clamp_magnitude(3.0), -2.0);
```

Examples for [`f16` and `f128`](clamp-magnitude-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1535), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1706), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1684), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1549).
