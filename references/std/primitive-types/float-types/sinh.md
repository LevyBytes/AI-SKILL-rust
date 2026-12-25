# Float types: `sinh`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `sinh`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn sinh(self) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0.

For all these types:

Hyperbolic sine function.

### Unspecified precision

For `f16`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

This function currently corresponds to the `sinhf` from libc on Unix
and Windows. Note that this might change in the future.

For `f32`:

The precision of this function is non-deterministic. This means it varies by platform, Rust version, and
can even differ within the same execution from one invocation to the next.
This function currently corresponds to the `sinhf` from libc on Unix
and Windows. Note that this might change in the future.

For `f64`:

The precision of this function is non-deterministic. This means it varies by platform, Rust version, and
can even differ within the same execution from one invocation to the next.
This function currently corresponds to the `sinh` from libc on Unix
and Windows. Note that this might change in the future.

For `f128`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

This function currently corresponds to the `sinhf128` from libc on Unix
and Windows. Note that this might change in the future.

### Examples

For `f64`:

```rust
let e = std::f64::consts::E;
let x = 1.0_f64;

let f = x.sinh();
// Solving sinh() at 1 gives `(e^2-1)/(2e)`
let g = ((e * e) - 1.0) / (2.0 * e);
let abs_difference = (f - g).abs();

assert!(abs_difference < 1e-10);
```

Examples for [`f16`, `f32` and `f128`](sinh-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L708), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L1015), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L1015), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L742).
