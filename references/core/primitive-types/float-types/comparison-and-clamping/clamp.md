# Float types: `clamp`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn clamp(self, min: f64, max: f64) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.50.0; const since 1.85.0.

For all these types:

Restrict a value to a certain interval unless it is NaN.

Returns `max` if `self` is greater than `max`, and `min` if `self` is
less than `min`. Otherwise this returns `self`.

Note that this function returns NaN if the initial value was NaN as
well. If the result is zero and among the three inputs `self`, `min`, and `max` there are
zeros with different sign, either `0.0` or `-0.0` is returned non-deterministically.

## Panics

Panics if `min > max`, `min` is NaN, or `max` is NaN.

## Examples

For `f16` and `f128`:

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16_math)] {

assert!((-3.0f16).clamp(-2.0, 1.0) == -2.0);
assert!((0.0f16).clamp(-2.0, 1.0) == 0.0);
assert!((2.0f16).clamp(-2.0, 1.0) == 1.0);
assert!((f16::NAN).clamp(-2.0, 1.0).is_nan());

// These always returns zero, but the sign (which is ignored by `==`) is non-deterministic.
assert!((0.0f16).clamp(-0.0, -0.0) == 0.0);
assert!((1.0f16).clamp(-0.0, 0.0) == 0.0);
// This is definitely a negative zero.
assert!((-1.0f16).clamp(-0.0, 1.0).is_sign_negative());
# }
```

For `f32` and `f64`:

```rust
assert!((-3.0f64).clamp(-2.0, 1.0) == -2.0);
assert!((0.0f64).clamp(-2.0, 1.0) == 0.0);
assert!((2.0f64).clamp(-2.0, 1.0) == 1.0);
assert!((f64::NAN).clamp(-2.0, 1.0).is_nan());

// These always returns zero, but the sign (which is ignored by `==`) is non-deterministic.
assert!((0.0f64).clamp(-0.0, -0.0) == 0.0);
assert!((1.0f64).clamp(-0.0, 0.0) == 0.0);
// This is definitely a negative zero.
assert!((-1.0f64).clamp(-0.0, 1.0).is_sign_negative());
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1490), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1664), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1642), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1504).
