# Float types: examples of `acos` for `f16`, `f32` and `f128`

## `acos` for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16_math)] {

let f = std::f16::consts::FRAC_PI_4;

// acos(cos(pi/4))
let abs_difference = (f.cos().acos() - std::f16::consts::FRAC_PI_4).abs();

assert!(abs_difference <= 1e-2);
# }
```

## `acos` for `f32`

```rust
let f = std::f32::consts::FRAC_PI_4;

// acos(cos(pi/4))
let abs_difference = (f.cos().acos() - std::f32::consts::FRAC_PI_4).abs();

assert!(abs_difference <= 1e-6);
```

## `acos` for `f128`

```rust
#![feature(f128)]
# #[cfg(target_has_reliable_f128_math)] {

let f = std::f128::consts::FRAC_PI_4;

// acos(cos(pi/4))
let abs_difference = (f.cos().acos() - std::f128::consts::FRAC_PI_4).abs();

assert!(abs_difference <= f128::EPSILON);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L439), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L785), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L785), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L473).
