# Float types: examples of `erfc` for `f16`, `f32` and `f128`

## `erfc` for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16_math)] {
let x: f16 = 0.123;

let one = x.erf() + x.erfc();
let abs_difference = (one - 1.0).abs();

assert!(abs_difference <= f16::EPSILON);
# }
```

## `erfc` for `f32`

```rust
#![feature(float_erf)]
let x: f32 = 0.123;

let one = x.erf() + x.erfc();
let abs_difference = (one - 1.0).abs();

assert!(abs_difference <= 1e-6);
```

## `erfc` for `f128`

```rust
#![feature(f128)]
#![feature(float_erf)]
# #[cfg(target_has_reliable_f128_math)] {
let x: f128 = 0.123;

let one = x.erf() + x.erfc();
let abs_difference = (one - 1.0).abs();

assert!(abs_difference <= f128::EPSILON);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L974), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L1246), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L1246), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L1011).
