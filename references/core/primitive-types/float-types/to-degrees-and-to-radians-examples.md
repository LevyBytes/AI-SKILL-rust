# Float types: examples of `to_degrees` and `to_radians` for `f16`, `f32` and `f128`

## `to_degrees` for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let angle = std::f16::consts::PI;

let abs_difference = (angle.to_degrees() - 180.0).abs();
assert!(abs_difference <= 0.5);
# }
```

## `to_radians` for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let angle = 180.0f16;

let abs_difference = (angle.to_radians() - std::f16::consts::PI).abs();

assert!(abs_difference <= 0.01);
# }
```

## `to_degrees` for `f32`

```rust
let angle = std::f32::consts::PI;

let abs_difference = (angle.to_degrees() - 180.0).abs();
# #[cfg(any(not(target_arch = "x86"), target_feature = "sse2"))]
assert!(abs_difference <= f32::EPSILON);
```

## `to_radians` for `f32`

```rust
let angle = 180.0f32;

let abs_difference = (angle.to_radians() - std::f32::consts::PI).abs();

assert!(abs_difference <= f32::EPSILON);
```

## `to_degrees` for `f128`

```rust
#![feature(f128)]
# #[cfg(target_has_reliable_f128)] {

let angle = std::f128::consts::PI;

let abs_difference = (angle.to_degrees() - 180.0).abs();
assert!(abs_difference <= f128::EPSILON);
# }
```

## `to_radians` for `f128`

```rust
#![feature(f128)]
# #[cfg(target_has_reliable_f128)] {

let angle = 180.0f128;

let abs_difference = (angle.to_radians() - std::f128::consts::PI).abs();

assert!(abs_difference <= 1e-30);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L793), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L999), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L998), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L795).
