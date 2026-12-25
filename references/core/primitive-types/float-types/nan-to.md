# Float types: `nan_to`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

```rust
#[must_use = "method returns a new float and does not mutate the original value"]
pub const fn nan_to(self, replacement: f64) -> f64
```

`impl f64`. Nightly-only: `float_nan_to`; const is nightly-only: `float_nan_to`.

Returns `self` if the value is not NaN, otherwise returns `replacement`
if `self` is NaN.

## Examples

For `f16` and `f128`:

```rust
#![feature(f16)]
#![feature(float_nan_to)]
# #[cfg(target_has_reliable_f16)] {

let n = f16::NAN;
let x = 2.0f16;
let y = f16::INFINITY;

assert_eq!(n.nan_to(0.0f16), 0.0f16);
assert_eq!(x.nan_to(0.0f16), 2.0f16);
assert_eq!(y.nan_to(0.0f16), f16::INFINITY);
# }
```

For `f32` and `f64`:

```rust
#![feature(float_nan_to)]

let n = f64::NAN;
let x = 2.0f64;
let y = f64::INFINITY;

assert_eq!(n.nan_to(0.0f64), 0.0f64);
assert_eq!(x.nan_to(0.0f64), 2.0f64);
assert_eq!(y.nan_to(0.0f64), f64::INFINITY);
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1749), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1903), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1881), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1763).
