# Float types: examples of `ln` for `f16`, `f32` and `f128`

## Examples for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16_math)] {

let one = 1.0f16;
// e^1
let e = one.exp();

// ln(e) - 1 == 0
let abs_difference = (e.ln() - 1.0).abs();

assert!(abs_difference <= 1e-2);
# }
```

## Examples for `f32`

```rust
let one = 1.0f32;
// e^1
let e = one.exp();

// ln(e) - 1 == 0
let abs_difference = (e.ln() - 1.0).abs();

assert!(abs_difference <= 1e-6);
```

## Examples for `f128`

```rust
#![feature(f128)]
# #[cfg(target_has_reliable_f128_math)] {

let one = 1.0f128;
// e^1
let e = one.exp();

// ln(e) - 1 == 0
let abs_difference = (e.ln() - 1.0).abs();

assert!(abs_difference <= f128::EPSILON);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L155), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L478), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L478), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L155).
