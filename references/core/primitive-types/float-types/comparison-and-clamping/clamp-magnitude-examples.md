# Float types: examples of `clamp_magnitude` for `f16` and `f128`

## Examples for `f16`

```rust
#![feature(f16)]
#![feature(clamp_magnitude)]
# #[cfg(target_has_reliable_f16)] {
assert_eq!(5.0f16.clamp_magnitude(3.0), 3.0);
assert_eq!((-5.0f16).clamp_magnitude(3.0), -3.0);
assert_eq!(2.0f16.clamp_magnitude(3.0), 2.0);
assert_eq!((-2.0f16).clamp_magnitude(3.0), -2.0);
# }
```

## Examples for `f128`

```rust
#![feature(f128)]
#![feature(clamp_magnitude)]
# #[cfg(all(target_arch = "x86_64", target_os = "linux"))] {
assert_eq!(5.0f128.clamp_magnitude(3.0), 3.0);
assert_eq!((-5.0f128).clamp_magnitude(3.0), -3.0);
assert_eq!(2.0f128.clamp_magnitude(3.0), 2.0);
assert_eq!((-2.0f128).clamp_magnitude(3.0), -2.0);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1535), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1706), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1684), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1549).
