# Float types: `log10`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `log10`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn log10(self) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0.

For all these types:

Returns the base 10 logarithm of the number.

This returns NaN when the number is negative, and negative infinity when number is zero.

### Unspecified precision

For `f16` and `f128`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

For `f32` and `f64`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

### Examples

For `f64`:

```rust
let hundred = 100.0_f64;

// log10(100) - 2 == 0
let abs_difference = (hundred.log10() - 2.0).abs();

assert!(abs_difference < 1e-10);
```

For all these types:

Non-positive values:

For `f16` and `f128`:

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16_math)] {

assert_eq!(0_f16.log10(), f16::NEG_INFINITY);
assert!((-42_f16).log10().is_nan());
# }
```

For `f32` and `f64`:

```rust
assert_eq!(0_f64.log10(), f64::NEG_INFINITY);
assert!((-42_f64).log10().is_nan());
```

Examples for [`f16`, `f32` and `f128`](log10-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L241), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L548), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L548), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L241).
