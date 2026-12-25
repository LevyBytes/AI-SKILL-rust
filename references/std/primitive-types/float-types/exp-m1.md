# Float types: `exp_m1`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `exp_m1`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn exp_m1(self) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0.

For all these types:

Returns `e^(self) - 1` in a way that is accurate even if the
number is close to zero.

### Unspecified precision

For `f16`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

This function currently corresponds to the `expm1f` from libc on Unix
and Windows. Note that this might change in the future.

For `f32`:

The precision of this function is non-deterministic. This means it varies by platform, Rust version, and
can even differ within the same execution from one invocation to the next.
This function currently corresponds to the `expm1f` from libc on Unix
and Windows. Note that this might change in the future.

For `f64`:

The precision of this function is non-deterministic. This means it varies by platform, Rust version, and
can even differ within the same execution from one invocation to the next.
This function currently corresponds to the `expm1` from libc on Unix
and Windows. Note that this might change in the future.

For `f128`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

This function currently corresponds to the `expm1f128` from libc on Unix
and Windows. Note that this might change in the future.

### Examples

For `f64`:

```rust
let x = 1e-16_f64;

// for very small x, e^x is approximately 1 + x + x^2 / 2
let approx = x + x * x / 2.0;
let abs_difference = (x.exp_m1() - approx).abs();

assert!(abs_difference < 1e-20);
```

Examples for [`f16`, `f32` and `f128`](exp-m1-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L626), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L947), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L947), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L660).
