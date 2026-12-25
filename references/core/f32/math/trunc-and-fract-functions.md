# `core::f32::math`: experimental `trunc` and `fract`

## `trunc`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn trunc(x: f32) -> f32
```

`core::f32::math::trunc`. Nightly-only: `core_float_math`.

Experimental version of `trunc` in `core`. See [`f32::trunc`](../../../std/primitive-types/float-types/trunc-and-fract.md#trunc) for details.

### Examples

```rust
#![feature(core_float_math)]

use core::f32;

let f = 3.7_f32;
let g = 3.0_f32;
let h = -3.7_f32;

assert_eq!(f32::math::trunc(f), 3.0);
assert_eq!(f32::math::trunc(g), 3.0);
assert_eq!(f32::math::trunc(h), -3.0);
```

_This standalone function is for testing only.
It will be stabilized as an inherent method._

## `fract`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn fract(x: f32) -> f32
```

`core::f32::math::fract`. Nightly-only: `core_float_math`.

Experimental version of `fract` in `core`. See [`f32::fract`](../../../std/primitive-types/float-types/trunc-and-fract.md#fract) for details.

### Examples

```rust
#![feature(core_float_math)]

use core::f32;

let x = 3.6_f32;
let y = -3.6_f32;
let abs_difference_x = (f32::math::fract(x) - 0.6).abs();
let abs_difference_y = (f32::math::fract(y) - (-0.6)).abs();

assert!(abs_difference_x <= f32::EPSILON);
assert!(abs_difference_y <= f32::EPSILON);
```

_This standalone function is for testing only.
It will be stabilized as an inherent method._

Source: [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L2065).
