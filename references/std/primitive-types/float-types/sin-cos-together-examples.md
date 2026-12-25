# Float types: examples of `sin_cos` for `f16`, `f32` and `f128`

## Examples for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16_math)] {

let x = std::f16::consts::FRAC_PI_4;
let f = x.sin_cos();

let abs_difference_0 = (f.0 - x.sin()).abs();
let abs_difference_1 = (f.1 - x.cos()).abs();

assert!(abs_difference_0 <= 1e-2);
assert!(abs_difference_1 <= 1e-2);
# }
```

## Examples for `f32`

```rust
let x = std::f32::consts::FRAC_PI_4;
let f = x.sin_cos();

let abs_difference_0 = (f.0 - x.sin()).abs();
let abs_difference_1 = (f.1 - x.cos()).abs();

assert!(abs_difference_0 <= 1e-4);
assert!(abs_difference_1 <= 1e-4);
```

## Examples for `f128`

```rust
#![feature(f128)]
# #[cfg(target_has_reliable_f128_math)] {

let x = std::f128::consts::FRAC_PI_4;
let f = x.sin_cos();

let abs_difference_0 = (f.0 - x.sin()).abs();
let abs_difference_1 = (f.1 - x.cos()).abs();

assert!(abs_difference_0 <= f128::EPSILON);
assert!(abs_difference_1 <= f128::EPSILON);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L592), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L918), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L918), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L626).
