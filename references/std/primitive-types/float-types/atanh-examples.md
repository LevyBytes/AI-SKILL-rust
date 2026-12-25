# Float types: examples of `atanh` for `f16`, `f32` and `f128`

## `atanh` for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16_math)] {

let x = std::f16::consts::FRAC_PI_6;
let f = x.tanh().atanh();

let abs_difference = (f - x).abs();

assert!(abs_difference <= 0.01);
# }
```

## `atanh` for `f32`

```rust
let x = std::f32::consts::FRAC_PI_6;
let f = x.tanh().atanh();

let abs_difference = (f - x).abs();

assert!(abs_difference <= 1e-5);
```

## `atanh` for `f128`

```rust
#![feature(f128)]
# #[cfg(target_has_reliable_f128_math)] {

let x = std::f128::consts::FRAC_PI_6;
let f = x.tanh().atanh();

let abs_difference = (f - x).abs();

assert!(abs_difference <= 1e-5);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L808), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L1101), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L1101), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L842).
