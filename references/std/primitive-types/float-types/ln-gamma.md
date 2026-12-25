# Float types: `ln_gamma`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `ln_gamma`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn ln_gamma(self) -> (f64, i32)
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Nightly-only: `float_gamma`.

For all these types:

Natural logarithm of the absolute value of the gamma function

The integer part of the tuple indicates the sign of the gamma function.

### Unspecified precision

For `f16`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

This function currently corresponds to the `lgamma_r` from libc on Unix
and Windows. Note that this might change in the future.

For `f32` and `f64`:

The precision of this function is non-deterministic. This means it varies by platform, Rust version, and
can even differ within the same execution from one invocation to the next.
This function currently corresponds to the `lgamma_r` from libc on Unix
and Windows. Note that this might change in the future.

For `f128`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

This function currently corresponds to the `lgammaf128_r` from libc on Unix
and Windows. Note that this might change in the future.

### Examples

For `f32` and `f64`:

```rust
#![feature(float_gamma)]
let x = 2.0f64;

let abs_difference = (x.ln_gamma().0 - 0.0).abs();

assert!(abs_difference <= f64::EPSILON);
```

Examples for [`f16` and `f128`](ln-gamma-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L900), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L1180), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L1180), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L935).
