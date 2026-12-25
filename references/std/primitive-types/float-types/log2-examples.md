# Float types: examples of `log2` for `f16`, `f32` and `f128`

## `log2` for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16_math)] {

let two = 2.0f16;

// log2(2) - 1 == 0
let abs_difference = (two.log2() - 1.0).abs();

assert!(abs_difference <= 1e-2);
# }
```

## `log2` for `f32`

```rust
let two = 2.0f32;

// log2(2) - 1 == 0
let abs_difference = (two.log2() - 1.0).abs();

assert!(abs_difference <= 1e-6);
```

## `log2` for `f128`

```rust
#![feature(f128)]
# #[cfg(target_has_reliable_f128_math)] {

let two = 2.0f128;

// log2(2) - 1 == 0
let abs_difference = (two.log2() - 1.0).abs();

assert!(abs_difference <= f128::EPSILON);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L241), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L548), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L548), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L241).
