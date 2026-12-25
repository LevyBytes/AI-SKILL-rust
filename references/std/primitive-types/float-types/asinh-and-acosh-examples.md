# Float types: examples of `asinh` and `acosh` for `f16`, `f32` and `f128`

## `asinh` for `f16` and `f128`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16_math)] {

let x = 1.0f16;
let f = x.sinh().asinh();

let abs_difference = (f - x).abs();

assert!(abs_difference <= f16::EPSILON);
# }
```

## `acosh` for `f16` and `f128`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16_math)] {

let x = 1.0f16;
let f = x.cosh().acosh();

let abs_difference = (f - x).abs();

assert!(abs_difference <= f16::EPSILON);
# }
```

## `asinh` for `f32`

```rust
let x = 1.0f32;
let f = x.sinh().asinh();

let abs_difference = (f - x).abs();

assert!(abs_difference <= 1e-6);
```

## `acosh` for `f32`

```rust
let x = 1.0f32;
let f = x.cosh().acosh();

let abs_difference = (f - x).abs();

assert!(abs_difference <= 1e-6);
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L808), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L1101), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L1101), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L842).
