# Float types: natural logarithm with `ln`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn ln(self) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0.

For all these types:

Returns the natural logarithm of the number.

This returns NaN when the number is negative, and negative infinity when number is zero.

## Unspecified precision

For `f16` and `f128`:

The precision of this function is non-deterministic. This means it varies by platform,
Rust version, and can even differ within the same execution from one invocation to the next.

For `f32` and `f64`:

The precision of this function is non-deterministic. This means it varies by platform, Rust version, and
can even differ within the same execution from one invocation to the next.

## Examples

For `f64`:

```rust
let one = 1.0_f64;
// e^1
let e = one.exp();

// ln(e) - 1 == 0
let abs_difference = (e.ln() - 1.0).abs();

assert!(abs_difference < 1e-10);
```

For all these types:

Non-positive values:

For `f16` and `f128`:

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16_math)] {

assert_eq!(0_f16.ln(), f16::NEG_INFINITY);
assert!((-42_f16).ln().is_nan());
# }
```

For `f32` and `f64`:

```rust
assert_eq!(0_f64.ln(), f64::NEG_INFINITY);
assert!((-42_f64).ln().is_nan());
```

Examples for [`f16`, `f32` and `f128`](ln-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L155), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L478), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L478), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L155).
