# Float types: `acos`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `acos`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn acos(self) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0.

For all these types:

Computes the arccosine of a number. Return value is in radians in
the range [0, pi] or NaN if the number is outside the range
[-1, 1].

### Unspecified precision

For `f16`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

This function currently corresponds to the `acosf` from libc on Unix
and Windows. Note that this might change in the future.

For `f32`:

The precision of this function is non-deterministic. This means it varies by platform, Rust version, and
can even differ within the same execution from one invocation to the next.
This function currently corresponds to the `acosf` from libc on Unix
and Windows. Note that this might change in the future.

For `f64`:

The precision of this function is non-deterministic. This means it varies by platform, Rust version, and
can even differ within the same execution from one invocation to the next.
This function currently corresponds to the `acos` from libc on Unix and
Windows. Note that this might change in the future.

For `f128`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

This function currently corresponds to the `acosf128` from libc on Unix
and Windows. Note that this might change in the future.

### Examples

For `f64`:

```rust
let f = std::f64::consts::FRAC_PI_4;

// acos(cos(pi/4))
let abs_difference = (f.cos().acos() - std::f64::consts::FRAC_PI_4).abs();

assert!(abs_difference < 1e-10);
```

Examples for [`f16`, `f32` and `f128`](acos-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L439), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L785), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L785), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L473).
