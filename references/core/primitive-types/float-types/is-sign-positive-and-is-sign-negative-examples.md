# Float types: examples of `is_sign_positive` and `is_sign_negative` for `f16`, `f32` and `f128`

## `is_sign_positive` for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let f = 7.0_f16;
let g = -7.0_f16;

assert!(f.is_sign_positive());
assert!(!g.is_sign_positive());
# }
```

## `is_sign_negative` for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let f = 7.0_f16;
let g = -7.0_f16;

assert!(!f.is_sign_negative());
assert!(g.is_sign_negative());
# }
```

## `is_sign_negative` for `f32`

```rust
let f = 7.0f32;
let g = -7.0f32;

assert!(!f.is_sign_negative());
assert!(g.is_sign_negative());
```

## `is_sign_positive` for `f128`

```rust
#![feature(f128)]

let f = 7.0_f128;
let g = -7.0_f128;

assert!(f.is_sign_positive());
assert!(!g.is_sign_positive());
```

## `is_sign_negative` for `f128`

```rust
#![feature(f128)]

let f = 7.0_f128;
let g = -7.0_f128;

assert!(!f.is_sign_negative());
assert!(g.is_sign_negative());
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L607), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L827), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L826), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L611).
