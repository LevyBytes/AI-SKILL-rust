# Float types: `hypot`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn hypot(self, other: f64) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0.

For all these types:

Compute the distance between the origin and a point (`x`, `y`) on the
Euclidean plane. Equivalently, compute the length of the hypotenuse of a
right-angle triangle with other sides having length `x.abs()` and
`y.abs()`.

## Unspecified precision

For `f16`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

This function currently corresponds to the `hypotf` from libc on Unix
and Windows. Note that this might change in the future.

For `f32`:

The precision of this function is non-deterministic. This means it varies by platform, Rust version, and
can even differ within the same execution from one invocation to the next.
This function currently corresponds to the `hypotf` from libc on Unix
and Windows. Note that this might change in the future.

For `f64`:

The precision of this function is non-deterministic. This means it varies by platform, Rust version, and
can even differ within the same execution from one invocation to the next.
This function currently corresponds to the `hypot` from libc on Unix
and Windows. Note that this might change in the future.

For `f128`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

This function currently corresponds to the `hypotf128` from libc on Unix
and Windows. Note that this might change in the future.

## Examples

For `f64`:

```rust
let x = 2.0_f64;
let y = 3.0_f64;

// sqrt(x^2 + y^2)
let abs_difference = (x.hypot(y) - (x.powi(2) + y.powi(2)).sqrt()).abs();

assert!(abs_difference < 1e-10);
```

Examples for [`f16`, `f32` and `f128`](hypot-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L318), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L682), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L682), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L352).
