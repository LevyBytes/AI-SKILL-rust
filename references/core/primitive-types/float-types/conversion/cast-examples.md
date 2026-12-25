# Float types: examples of `cast` for `f16`, `f32` and `f128`

## For `f16`

```rust
#![feature(float_conversions, f16)]
# #[cfg(target_has_reliable_f16)] {

let x = 1.5_f16;
assert_eq!(x.cast::<f32>(), 1.5_f32);
# }
```

## For `f32`

```rust
#![feature(float_conversions)]

let x = 1.5_f32;
assert_eq!(x.cast::<f64>(), 1.5_f64);
```

## For `f128`

```rust
#![feature(float_conversions, f128)]
# #[cfg(target_has_reliable_f128)] {

let x = 1.5_f128;
assert_eq!(x.cast::<f64>(), 1.5_f64);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1044), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1240), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1222), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1048).
