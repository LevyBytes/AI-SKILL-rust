# Float types: examples of `EXPONENT_MASK` for `f16`, `f32` and `f128`

## `EXPONENT_MASK` for `f16`

```rust
#![feature(float_masks)]
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {
let exponent_mask = f16::EXPONENT_MASK;

fn get_exp(a: f16) -> i16 {
    let bias = 15;
    let biased = a.to_bits() & f16::EXPONENT_MASK;
    (biased >> (f16::MANTISSA_DIGITS - 1)).cast_signed() - bias
}

assert_eq!(get_exp(0.5), -1);
assert_eq!(get_exp(1.0), 0);
assert_eq!(get_exp(2.0), 1);
assert_eq!(get_exp(4.0), 2);
# }
```

## `EXPONENT_MASK` for `f32`

```rust
#![feature(float_masks)]
fn get_exp(a: f32) -> i32 {
    let bias = 127;
    let biased = a.to_bits() & f32::EXPONENT_MASK;
    (biased >> (f32::MANTISSA_DIGITS - 1)).cast_signed() - bias
}

assert_eq!(get_exp(0.5), -1);
assert_eq!(get_exp(1.0), 0);
assert_eq!(get_exp(2.0), 1);
assert_eq!(get_exp(4.0), 2);
```

## `EXPONENT_MASK` for `f128`

```rust
#![feature(float_masks)]
#![feature(f128)]
# #[cfg(target_has_reliable_f128)] {
fn get_exp(a: f128) -> i128 {
    let bias = 16383;
    let biased = a.to_bits() & f128::EXPONENT_MASK;
    (biased >> (f128::MANTISSA_DIGITS - 1)).cast_signed() - bias
}

assert_eq!(get_exp(0.5), -1);
assert_eq!(get_exp(1.0), 0);
assert_eq!(get_exp(2.0), 1);
assert_eq!(get_exp(4.0), 2);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L361), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L603), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L602), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L367).
