# `core::f64::math`: experimental `floor` and `ceil`

## `floor`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn floor(x: f64) -> f64
```

`core::f64::math::floor`. Nightly-only: `core_float_math`.

Experimental version of `floor` in `core`. See [`f64::floor`](../../../std/primitive-types/float-types/floor-and-ceil.md#floor) for details.

### Examples

```rust
#![feature(core_float_math)]

use core::f64;

let f = 3.7_f64;
let g = 3.0_f64;
let h = -3.7_f64;

assert_eq!(f64::math::floor(f), 3.0);
assert_eq!(f64::math::floor(g), 3.0);
assert_eq!(f64::math::floor(h), -4.0);
```

_This standalone function is for testing only.
It will be stabilized as an inherent method._

## `ceil`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn ceil(x: f64) -> f64
```

`core::f64::math::ceil`. Nightly-only: `core_float_math`.

Experimental version of `ceil` in `core`. See [`f64::ceil`](../../../std/primitive-types/float-types/floor-and-ceil.md#ceil) for details.

### Examples

```rust
#![feature(core_float_math)]

use core::f64;

let f = 3.01_f64;
let g = 4.0_f64;

assert_eq!(f64::math::ceil(f), 4.0);
assert_eq!(f64::math::ceil(g), 4.0);
```

_This standalone function is for testing only.
It will be stabilized as an inherent method._

Source: [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1920).
