# Float types: logarithm in any base with `log`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn log(self, base: f64) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0.

For all these types:

Returns the logarithm of the number with respect to an arbitrary base.

This returns NaN when the number is negative, and negative infinity when number is zero.

The result might not be correctly rounded owing to implementation details;
`self.log2()` can produce more accurate results for base 2, and
`self.log10()` can produce more accurate results for base 10.

## Unspecified precision

For `f16` and `f128`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

For `f32` and `f64`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

## Examples

For `f64`:

```rust
let twenty_five = 25.0_f64;

// log5(25) - 2 == 0
let abs_difference = (twenty_five.log(5.0) - 2.0).abs();

assert!(abs_difference < 1e-10);
```

For all these types:

Non-positive values:

For `f16` and `f128`:

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16_math)] {

assert_eq!(0_f16.log(10.0), f16::NEG_INFINITY);
assert!((-42_f16).log(10.0).is_nan());
# }
```

For `f32` and `f64`:

```rust
assert_eq!(0_f64.log(10.0), f64::NEG_INFINITY);
assert!((-42_f64).log(10.0).is_nan());
```

Examples for [`f16`, `f32` and `f128`](log-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L200), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L515), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L515), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L200).
