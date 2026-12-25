# Float types: `erfc`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `erfc`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn erfc(self) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Nightly-only: `float_erf`.

For all these types:

Complementary error function.

### Unspecified precision

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

For `f16` and `f32`:

This function currently corresponds to the `erfcf` from libc on Unix
and Windows. Note that this might change in the future.

For `f64`:

This function currently corresponds to the `erfc` from libc on Unix
and Windows. Note that this might change in the future.

For `f128`:

This function currently corresponds to the `erfcf128` from libc on Unix
and Windows. Note that this might change in the future.

### Examples

For `f64`:

```rust
#![feature(float_erf)]
let x: f64 = 0.123;

let one = x.erf() + x.erfc();
let abs_difference = (one - 1.0).abs();

assert!(abs_difference <= 1e-10);
```

Examples for [`f16`, `f32` and `f128`](erfc-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L974), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L1246), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L1246), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L1011).
