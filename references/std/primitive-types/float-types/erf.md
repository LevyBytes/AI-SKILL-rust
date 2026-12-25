# Float types: `erf`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `erf`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn erf(self) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Nightly-only: `float_erf`.

For all these types:

Error function.

### Unspecified precision

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

For `f16` and `f32`:

This function currently corresponds to the `erff` from libc on Unix
and Windows. Note that this might change in the future.

For `f64`:

This function currently corresponds to the `erf` from libc on Unix
and Windows. Note that this might change in the future.

For `f128`:

This function currently corresponds to the `erff128` from libc on Unix
and Windows. Note that this might change in the future.

### Examples

For `f32` and `f64`:

```rust
#![feature(float_erf)]
/// The error function relates what percent of a normal distribution lies
/// within `x` standard deviations (scaled by `1/sqrt(2)`).
fn within_standard_deviations(x: f64) -> f64 {
    (x * std::f64::consts::FRAC_1_SQRT_2).erf() * 100.0
}

// 68% of a normal distribution is within one standard deviation
assert!((within_standard_deviations(1.0) - 68.269).abs() < 0.01);
// 95% of a normal distribution is within two standard deviations
assert!((within_standard_deviations(2.0) - 95.450).abs() < 0.01);
// 99.7% of a normal distribution is within three standard deviations
assert!((within_standard_deviations(3.0) - 99.730).abs() < 0.01);
```

Examples for [`f16` and `f128`](erf-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L974), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L1246), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L1246), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L1011).
