# `core::f64::math::cbrt` function

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn cbrt(x: f64) -> f64
```

`core::f64::math::cbrt`. Nightly-only: `core_float_math`.

Experimental version of `cbrt` in `core`. See [`f64::cbrt`](../../../std/primitive-types/float-types/cbrt.md#cbrt) for details.

## Examples

```rust
#![feature(core_float_math)]

use core::f64;

let x = 8.0_f64;

// x^(1/3) - 2 == 0
let abs_difference = (f64::math::cbrt(x) - 2.0).abs();

assert!(abs_difference < 1e-10);
```

_This standalone function is for testing only.
It will be stabilized as an inherent method._

Source: [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L2307).
