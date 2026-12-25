# `f16`: `cbrt`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn cbrt(self) -> f16
```

`impl f16`. Nightly-only: `f16`.

Returns the cube root of a number.

## Unspecified precision

[Precision varies by platform, Rust version and call](../../../std/primitive-types/float-types/ln.md#unspecified-precision).

This function currently corresponds to the `cbrtf` from libc on Unix
and Windows. Note that this might change in the future.

## Examples

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let x = 8.0f16;

// x^(1/3) - 2 == 0
let abs_difference = (x.cbrt() - 2.0).abs();

assert!(abs_difference <= f16::EPSILON);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L2167).
