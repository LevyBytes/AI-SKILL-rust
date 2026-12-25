# `core::f32::math::cbrt` function

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn cbrt(x: f32) -> f32
```

`core::f32::math::cbrt`. Nightly-only: `core_float_math`.

Experimental version of `cbrt` in `core`. See [`f32::cbrt`](../../../std/primitive-types/float-types/cbrt.md#cbrt) for details.

## Unspecified precision

The precision of this function is non-deterministic. This means it varies by platform, Rust version, and
can even differ within the same execution from one invocation to the next.
This function currently corresponds to the `cbrtf` from libc on Unix
and Windows. Note that this might change in the future.

## Examples

```rust
#![feature(core_float_math)]

use core::f32;

let x = 8.0f32;

// x^(1/3) - 2 == 0
let abs_difference = (f32::math::cbrt(x) - 2.0).abs();

assert!(abs_difference <= 1e-6);
```

_This standalone function is for testing only.
It will be stabilized as an inherent method._

Source: [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L2336).
