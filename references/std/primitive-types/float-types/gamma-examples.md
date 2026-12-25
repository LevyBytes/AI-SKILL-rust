# Float types: examples of `gamma` for `f16`, `f32` and `f128`

## `gamma` for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16_math)] {

let x = 5.0f16;

let abs_difference = (x.gamma() - 24.0).abs();

assert!(abs_difference <= f16::EPSILON);
# }
```

## `gamma` for `f32`

```rust
#![feature(float_gamma)]
let x = 5.0f32;

let abs_difference = (x.gamma() - 24.0).abs();

assert!(abs_difference <= 1e-5);
```

## `gamma` for `f128`

```rust
#![feature(f128)]
#![feature(float_gamma)]
# #[cfg(target_has_reliable_f128_math)] {

let x = 5.0f128;

let abs_difference = (x.gamma() - 24.0).abs();

assert!(abs_difference <= f128::EPSILON);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L900), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L1180), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L1180), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L935).
