# Float types: `clamp_to`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

```rust
#[must_use]
pub fn clamp_to<R>(self, range: R) -> Self
where
    R: ClampBounds<Self>,
```

`impl f64`. Nightly-only: `clamp_to`.

Restrict a value to a certain range, unless it is NaN.

This is largely equal to `max`, `min`, or `clamp`, depending on whether the range is
`min..`, `..=max`, or `min..=max`, respectively. However, unlike `max` and `min`, it will
panic if any bound is NaN.

Note that this function returns NaN if the initial value was NaN as
well.

Exclusive ranges are not permitted.

## Panics

Panics on `min..=max` if `min > max`, or if any bound is NaN.

## Examples

For `f16` and `f128`:

```rust
#![feature(f16, clamp_to)]
# #[cfg(target_has_reliable_f16_math)] {
assert_eq!((-3.0f16).clamp_to(-2.0..=1.0), -2.0);
assert_eq!(0.0f16.clamp_to(-2.0..=1.0), 0.0);
assert_eq!(2.0f16.clamp_to(..=1.0), 1.0);
assert_eq!(5.0f16.clamp_to(7.0..), 7.0);
assert!(f16::NAN.clamp_to(1.0..=2.0).is_nan());
# }
```

For `f32` and `f64`:

```rust
#![feature(clamp_to)]
assert_eq!((-3.0f64).clamp_to(-2.0..=1.0), -2.0);
assert_eq!(0.0f64.clamp_to(-2.0..=1.0), 0.0);
assert_eq!(2.0f64.clamp_to(..=1.0), 1.0);
assert_eq!(5.0f64.clamp_to(7.0..), 7.0);
assert!(f64::NAN.clamp_to(1.0..=2.0).is_nan());
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1571), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1740), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1718), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1585).
