# `core::f32::math::sqrt` function

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn sqrt(x: f32) -> f32
```

`core::f32::math::sqrt`. Nightly-only: `core_float_math`.

Experimental version of `sqrt` in `core`. See [`f32::sqrt`](../../../std/primitive-types/float-types/sqrt.md#sqrt) for details.

## Examples

```rust
#![feature(core_float_math)]

use core::f32;

let positive = 4.0_f32;
let negative = -4.0_f32;
let negative_zero = -0.0_f32;

assert_eq!(f32::math::sqrt(positive), 2.0);
assert!(f32::math::sqrt(negative).is_nan());
assert_eq!(f32::math::sqrt(negative_zero), negative_zero);
```

_This standalone function is for testing only.
It will be stabilized as an inherent method._

Source: [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L2261).
