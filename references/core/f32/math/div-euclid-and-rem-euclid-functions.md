# `core::f32::math`: experimental `div_euclid` and `rem_euclid`

## `div_euclid`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn div_euclid(x: f32, rhs: f32) -> f32
```

`core::f32::math::div_euclid`. Nightly-only: `core_float_math`.

Experimental version of `div_euclid` in `core`. See [`f32::div_euclid`](../../../std/primitive-types/float-types/div-euclid-and-rem-euclid.md#div_euclid) for details.

### Examples

```rust
#![feature(core_float_math)]

use core::f32;

let a: f32 = 7.0;
let b = 4.0;
assert_eq!(f32::math::div_euclid(a, b), 1.0); // 7.0 > 4.0 * 1.0
assert_eq!(f32::math::div_euclid(-a, b), -2.0); // -7.0 >= 4.0 * -2.0
assert_eq!(f32::math::div_euclid(a, -b), -1.0); // 7.0 >= -4.0 * -1.0
assert_eq!(f32::math::div_euclid(-a, -b), 2.0); // -7.0 >= -4.0 * 2.0
```

_This standalone function is for testing only.
It will be stabilized as an inherent method._

## `rem_euclid`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn rem_euclid(x: f32, rhs: f32) -> f32
```

`core::f32::math::rem_euclid`. Nightly-only: `core_float_math`.

Experimental version of `rem_euclid` in `core`. See [`f32::rem_euclid`](../../../std/primitive-types/float-types/div-euclid-and-rem-euclid.md#rem_euclid) for details.

### Examples

```rust
#![feature(core_float_math)]

use core::f32;

let a: f32 = 7.0;
let b = 4.0;
assert_eq!(f32::math::rem_euclid(a, b), 3.0);
assert_eq!(f32::math::rem_euclid(-a, b), 1.0);
assert_eq!(f32::math::rem_euclid(a, -b), 3.0);
assert_eq!(f32::math::rem_euclid(-a, -b), 1.0);
// limitation due to round-off error
assert!(f32::math::rem_euclid(-f32::EPSILON, 3.0) != 0.0);
```

_This standalone function is for testing only.
It will be stabilized as an inherent method._

Source: [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L2168).
