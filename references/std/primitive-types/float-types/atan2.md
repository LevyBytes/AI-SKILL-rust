# Float types: `atan2`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `atan2`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn atan2(self, other: f64) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0.

For all these types:

Computes the four quadrant arctangent of `self` (`y`) and `other` (`x`) in radians.

 | `x`     | `y`     | Piecewise Definition | Range         |
 |---------|---------|----------------------|---------------|
 | `>= +0` | `>= +0` | `arctan(y/x)`        | `[+0, +pi/2]` |
 | `>= +0` | `<= -0` | `arctan(y/x)`        | `[-pi/2, -0]` |
 | `<= -0` | `>= +0` | `arctan(y/x) + pi`   | `[+pi/2, +pi]`|
 | `<= -0` | `<= -0` | `arctan(y/x) - pi`   | `[-pi, -pi/2]`|

### Unspecified precision

For `f16`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

This function currently corresponds to the `atan2f` from libc on Unix
and Windows. Note that this might change in the future.

For `f32`:

The precision of this function is non-deterministic. This means it varies by platform, Rust version, and
can even differ within the same execution from one invocation to the next.
This function currently corresponds to the `atan2f` from libc on Unix
and Windows. Note that this might change in the future.

For `f64`:

The precision of this function is non-deterministic. This means it varies by platform, Rust version, and
can even differ within the same execution from one invocation to the next.
This function currently corresponds to the `atan2` from libc on Unix
and Windows. Note that this might change in the future.

For `f128`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

This function currently corresponds to the `atan2f128` from libc on Unix
and Windows. Note that this might change in the future.

### Examples

For `f64`:

```rust
// Positive angles measured counter-clockwise
// from positive x axis
// -pi/4 radians (45 deg clockwise)
let x1 = 3.0_f64;
let y1 = -3.0_f64;

// 3pi/4 radians (135 deg counter-clockwise)
let x2 = -3.0_f64;
let y2 = 3.0_f64;

let abs_difference_1 = (y1.atan2(x1) - (-std::f64::consts::FRAC_PI_4)).abs();
let abs_difference_2 = (y2.atan2(x2) - (3.0 * std::f64::consts::FRAC_PI_4)).abs();

assert!(abs_difference_1 < 1e-10);
assert!(abs_difference_2 < 1e-10);
```

Examples for [`f16`, `f32` and `f128`](atan2-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L508), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L844), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L844), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L542).
