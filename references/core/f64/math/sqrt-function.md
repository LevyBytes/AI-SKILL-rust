# `core::f64::math::sqrt` function

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn sqrt(x: f64) -> f64
```

`core::f64::math::sqrt`. Nightly-only: `core_float_math`.

Experimental version of `sqrt` in `core`. See [`f64::sqrt`](../../../std/primitive-types/float-types/sqrt.md#sqrt) for details.

## Examples

```rust
#![feature(core_float_math)]

use core::f64;

let positive = 4.0_f64;
let negative = -4.0_f64;
let negative_zero = -0.0_f64;

assert_eq!(f64::math::sqrt(positive), 2.0);
assert!(f64::math::sqrt(negative).is_nan());
assert_eq!(f64::math::sqrt(negative_zero), negative_zero);
```

_This standalone function is for testing only.
It will be stabilized as an inherent method._

Source: [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L2239).
