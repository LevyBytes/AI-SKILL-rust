# Float types: examples of `recip` for `f16`, `f32` and `f128`

## For `f16` and `f128`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let x = 2.0_f16;
let abs_difference = (x.recip() - (1.0 / x)).abs();

assert!(abs_difference <= f16::EPSILON);
# }
```

## For `f32`

```rust
let x = 2.0_f32;
let abs_difference = (x.recip() - (1.0 / x)).abs();

assert!(abs_difference <= f32::EPSILON);
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L767), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L974), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L973), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L769).
