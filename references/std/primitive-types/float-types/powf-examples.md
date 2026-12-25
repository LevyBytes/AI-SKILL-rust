# Float types: examples of `powf` for `f16`, `f32` and `f128`

## `powf` for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16_math)] {

let x = 2.0_f16;
let abs_difference = (x.powf(2.0) - (x * x)).abs();
assert!(abs_difference <= 1e-1);

assert_eq!(f16::powf(1.0, f16::NAN), 1.0);
assert_eq!(f16::powf(f16::NAN, 0.0), 1.0);
assert_eq!(f16::powf(0.0, 0.0), 1.0);
# }
```

## `powf` for `f32`

```rust
let x = 2.0_f32;
let abs_difference = (x.powf(2.0) - (x * x)).abs();
assert!(abs_difference <= 1e-5);

assert_eq!(f32::powf(1.0, f32::NAN), 1.0);
assert_eq!(f32::powf(f32::NAN, 0.0), 1.0);
assert_eq!(f32::powf(0.0, 0.0), 1.0);
```

## `powf` for `f128`

```rust
#![feature(f128)]
# #[cfg(target_has_reliable_f128_math)] {

let x = 2.0_f128;
let abs_difference = (x.powf(2.0) - (x * x)).abs();
assert!(abs_difference <= f128::EPSILON);

assert_eq!(f128::powf(1.0, f128::NAN), 1.0);
assert_eq!(f128::powf(f128::NAN, 0.0), 1.0);
assert_eq!(f128::powf(0.0, 0.0), 1.0);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L52), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L330), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L330), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L52).
