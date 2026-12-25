# `core::f64::math::powi` function

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn powi(x: f64, n: i32) -> f64
```

`core::f64::math::powi`. Nightly-only: `core_float_math`.

Experimental version of `powi` in `core`. See [`f64::powi`](../../../std/primitive-types/float-types/powi.md#powi) for details.

## Examples

```rust
#![feature(core_float_math)]

use core::f64;

let x = 2.0_f64;
let abs_difference = (f64::math::powi(x, 2) - (x * x)).abs();
assert!(abs_difference <= 1e-6);

assert_eq!(f64::math::powi(f64::NAN, 0), 1.0);
```

_This standalone function is for testing only.
It will be stabilized as an inherent method._

Source: [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L2209).
