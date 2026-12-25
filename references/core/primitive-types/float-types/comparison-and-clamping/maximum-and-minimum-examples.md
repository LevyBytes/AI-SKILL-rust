# Float types: examples of `maximum` and `minimum` for `f16`, `f32` and `f128`

## `maximum` for `f16`

```rust
#![feature(f16)]
#![feature(float_minimum_maximum)]
# #[cfg(target_has_reliable_f16)] {

let x = 1.0f16;
let y = 2.0f16;

assert_eq!(x.maximum(y), y);
assert!(x.maximum(f16::NAN).is_nan());
# }
```

## `minimum` for `f16`

```rust
#![feature(f16)]
#![feature(float_minimum_maximum)]
# #[cfg(target_has_reliable_f16)] {

let x = 1.0f16;
let y = 2.0f16;

assert_eq!(x.minimum(y), x);
assert!(x.minimum(f16::NAN).is_nan());
# }
```

## `maximum` for `f32`

```rust
#![feature(float_minimum_maximum)]
let x = 1.0f32;
let y = 2.0f32;

assert_eq!(x.maximum(y), y);
assert!(x.maximum(f32::NAN).is_nan());
```

## `minimum` for `f32`

```rust
#![feature(float_minimum_maximum)]
let x = 1.0f32;
let y = 2.0f32;

assert_eq!(x.minimum(y), x);
assert!(x.minimum(f32::NAN).is_nan());
```

## `maximum` for `f128`

```rust
#![feature(f128)]
#![feature(float_minimum_maximum)]
# #[cfg(any(miri, target_has_reliable_f128_math))] { // Miri uses softfloats, always works

let x = 1.0f128;
let y = 2.0f128;

assert_eq!(x.maximum(y), y);
assert!(x.maximum(f128::NAN).is_nan());
# }
```

## `minimum` for `f128`

```rust
#![feature(f128)]
#![feature(float_minimum_maximum)]
# #[cfg(any(miri, target_has_reliable_f128_math))] { // Miri uses softfloats, always works

let x = 1.0f128;
let y = 2.0f128;

assert_eq!(x.minimum(y), x);
assert!(x.minimum(f128::NAN).is_nan());
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L920), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1112), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1112), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L924).
