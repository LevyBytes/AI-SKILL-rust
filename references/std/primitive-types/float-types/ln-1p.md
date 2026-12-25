# Float types: `ln_1p`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `ln_1p`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn ln_1p(self) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0.

For all these types:

Returns `ln(1+n)` (natural logarithm) more accurately than if
the operations were performed separately.

This returns NaN when `n < -1.0`, and negative infinity when `n == -1.0`.

### Unspecified precision

For `f16`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

This function currently corresponds to the `log1pf` from libc on Unix
and Windows. Note that this might change in the future.

For `f32`:

The precision of this function is non-deterministic. This means it varies by platform, Rust version, and
can even differ within the same execution from one invocation to the next.
This function currently corresponds to the `log1pf` from libc on Unix
and Windows. Note that this might change in the future.

For `f64`:

The precision of this function is non-deterministic. This means it varies by platform, Rust version, and
can even differ within the same execution from one invocation to the next.
This function currently corresponds to the `log1p` from libc on Unix
and Windows. Note that this might change in the future.

For `f128`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

This function currently corresponds to the `log1pf128` from libc on Unix
and Windows. Note that this might change in the future.

### Examples

For `f64`:

```rust
let x = 1e-16_f64;

// for very small x, ln(1 + x) is approximately x - x^2 / 2
let approx = x - x * x / 2.0;
let abs_difference = (x.ln_1p() - approx).abs();

assert!(abs_difference < 1e-20);
```

For all these types:

Out-of-range values:

For `f16` and `f128`:

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16_math)] {

assert_eq!((-1.0_f16).ln_1p(), f16::NEG_INFINITY);
assert!((-2.0_f16).ln_1p().is_nan());
# }
```

For `f32` and `f64`:

```rust
assert_eq!((-1.0_f64).ln_1p(), f64::NEG_INFINITY);
assert!((-2.0_f64).ln_1p().is_nan());
```

Examples for [`f16`, `f32` and `f128`](ln-1p-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L626), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L947), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L947), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L660).
