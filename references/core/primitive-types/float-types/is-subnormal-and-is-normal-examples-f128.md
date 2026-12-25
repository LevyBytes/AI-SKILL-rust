# Float types: examples of `is_subnormal` and `is_normal` for `f128`

## `is_subnormal` for `f128`

```rust
#![feature(f128)]
# #[cfg(target_has_reliable_f128)] {

let min = f128::MIN_POSITIVE; // 3.362103143e-4932f128
let max = f128::MAX;
let lower_than_min = 1.0e-4960_f128;
let zero = 0.0_f128;

assert!(!min.is_subnormal());
assert!(!max.is_subnormal());

assert!(!zero.is_subnormal());
assert!(!f128::NAN.is_subnormal());
assert!(!f128::INFINITY.is_subnormal());
// Values between `0` and `min` are Subnormal.
assert!(lower_than_min.is_subnormal());
# }
```

## `is_normal` for `f128`

```rust
#![feature(f128)]
# #[cfg(target_has_reliable_f128)] {

let min = f128::MIN_POSITIVE; // 3.362103143e-4932f128
let max = f128::MAX;
let lower_than_min = 1.0e-4960_f128;
let zero = 0.0_f128;

assert!(min.is_normal());
assert!(max.is_normal());

assert!(!zero.is_normal());
assert!(!f128::NAN.is_normal());
assert!(!f128::INFINITY.is_normal());
// Values between `0` and `min` are Subnormal.
assert!(!lower_than_min.is_normal());
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L519), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L743), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L742), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L524).
