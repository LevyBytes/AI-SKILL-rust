# Float types: `copysign`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn copysign(self, sign: f64) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`; const is nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.35.0; const since 1.85.0.

For all these types:

Returns a number composed of the magnitude of `self` and the sign of
`sign`.

Equal to `self` if the sign of `self` and `sign` are the same, otherwise equal to `-self`.
If `self` is a NaN, then a NaN with the same payload as `self` and the sign bit of `sign` is
returned.

If `sign` is a NaN, then this operation will still carry over its sign into the result. Note
that IEEE 754 doesn't assign any meaning to the sign bit in case of a NaN, and as Rust
doesn't guarantee that the bit pattern of NaNs are conserved over arithmetic operations, the
result of `copysign` with `sign` being a NaN might produce an unexpected or non-portable
result. See the [specification of NaN bit patterns](nan-bit-patterns.md#nan-bit-patterns) for more
info.

## Examples

For `f16` and `f128`:

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let f = 3.5_f16;

assert_eq!(f.copysign(0.42), 3.5_f16);
assert_eq!(f.copysign(-0.42), -3.5_f16);
assert_eq!((-f).copysign(0.42), 3.5_f16);
assert_eq!((-f).copysign(-0.42), -3.5_f16);

assert!(f16::NAN.copysign(1.0).is_nan());
# }
```

For `f32` and `f64`:

```rust
let f = 3.5_f64;

assert_eq!(f.copysign(0.42), 3.5_f64);
assert_eq!(f.copysign(-0.42), -3.5_f64);
assert_eq!((-f).copysign(0.42), 3.5_f64);
assert_eq!((-f).copysign(-0.42), -3.5_f64);

assert!(f64::NAN.copysign(1.0).is_nan());
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1667), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1824), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1802), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1681).
