# Float types: examples of `max` and `min` for `f16`, `f32` and `f128`

## `max` for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let x = 1.0f16;
let y = 2.0f16;

assert_eq!(x.max(y), y);
assert_eq!(x.max(f16::NAN), x);
# }
```

## `min` for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let x = 1.0f16;
let y = 2.0f16;

assert_eq!(x.min(y), x);
assert_eq!(x.min(f16::NAN), x);
# }
```

## `max` for `f32`

```rust
let x = 1.0f32;
let y = 2.0f32;

assert_eq!(x.max(y), y);
assert_eq!(x.max(f32::NAN), x);
```

## `min` for `f32`

```rust
let x = 1.0f32;
let y = 2.0f32;

assert_eq!(x.min(y), x);
assert_eq!(x.min(f32::NAN), x);
```

## `max` for `f128`

```rust
#![feature(f128)]
# #[cfg(any(miri, target_has_reliable_f128_math))] { // Miri uses softfloats, always works

let x = 1.0f128;
let y = 2.0f128;

assert_eq!(x.max(y), y);
assert_eq!(x.max(f128::NAN), x);
# }
```

## `min` for `f128`

```rust
#![feature(f128)]
# #[cfg(any(miri, target_has_reliable_f128_math))] { // Miri uses softfloats, always works

let x = 1.0f128;
let y = 2.0f128;

assert_eq!(x.min(y), x);
assert_eq!(x.min(f128::NAN), x);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L857), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1058), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1058), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L861).
