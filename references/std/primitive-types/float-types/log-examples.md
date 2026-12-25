# Float types: examples of `log` for `f16`, `f32` and `f128`

## Examples for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16_math)] {

let five = 5.0f16;

// log5(5) - 1 == 0
let abs_difference = (five.log(5.0) - 1.0).abs();

assert!(abs_difference <= 1e-2);
# }
```

## Examples for `f32`

```rust
let five = 5.0f32;

// log5(5) - 1 == 0
let abs_difference = (five.log(5.0) - 1.0).abs();

assert!(abs_difference <= 1e-6);
```

## Examples for `f128`

```rust
#![feature(f128)]
# #[cfg(target_has_reliable_f128_math)] {

let five = 5.0f128;

// log5(5) - 1 == 0
let abs_difference = (five.log(5.0) - 1.0).abs();

assert!(abs_difference <= f128::EPSILON);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L200), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L515), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L515), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L200).
