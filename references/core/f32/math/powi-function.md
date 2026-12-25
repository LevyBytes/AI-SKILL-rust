# `core::f32::math::powi` function

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn powi(x: f32, n: i32) -> f32
```

`core::f32::math::powi`. Nightly-only: `core_float_math`.

Experimental version of `powi` in `core`. See [`f32::powi`](../../../std/primitive-types/float-types/powi.md#powi) for details.

## Examples

```rust
#![feature(core_float_math)]

use core::f32;

let x = 2.0_f32;
let abs_difference = (f32::math::powi(x, 2) - (x * x)).abs();
assert!(abs_difference <= 1e-5);

assert_eq!(f32::math::powi(f32::NAN, 0), 1.0);
```

_This standalone function is for testing only.
It will be stabilized as an inherent method._

Source: [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L2231).
