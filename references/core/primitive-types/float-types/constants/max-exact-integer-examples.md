# Float types: examples of `MAX_EXACT_INTEGER` for `f16`, `f32` and `f128`

## `MAX_EXACT_INTEGER` for `f16`

```rust
#![feature(f16)]
#![feature(float_exact_integer_constants)]
# // FIXME(#152635): Float rounding on `i586` does not adhere to IEEE 754
# #[cfg(not(all(target_arch = "x86", not(target_feature = "sse"))))] {
# #[cfg(target_has_reliable_f16)] {
let max_exact_int = f16::MAX_EXACT_INTEGER;
assert_eq!(max_exact_int, max_exact_int as f16 as i16);
assert_eq!(max_exact_int + 1, (max_exact_int + 1) as f16 as i16);
assert_ne!(max_exact_int + 2, (max_exact_int + 2) as f16 as i16);

// Beyond `f16::MAX_EXACT_INTEGER`, multiple integers can map to one float value
assert_eq!((max_exact_int + 1) as f16, (max_exact_int + 2) as f16);
# }}
```

## `MAX_EXACT_INTEGER` for `f32`

```rust
#![feature(float_exact_integer_constants)]
# // FIXME(#152635): Float rounding on `i586` does not adhere to IEEE 754
# #[cfg(not(all(target_arch = "x86", not(target_feature = "sse"))))] {
let max_exact_int = f32::MAX_EXACT_INTEGER;
assert_eq!(max_exact_int, max_exact_int as f32 as i32);
assert_eq!(max_exact_int + 1, (max_exact_int + 1) as f32 as i32);
assert_ne!(max_exact_int + 2, (max_exact_int + 2) as f32 as i32);

// Beyond `f32::MAX_EXACT_INTEGER`, multiple integers can map to one float value
assert_eq!((max_exact_int + 1) as f32, (max_exact_int + 2) as f32);
# }
```

## `MAX_EXACT_INTEGER` for `f128`

```rust
#![feature(f128)]
#![feature(float_exact_integer_constants)]
# // FIXME(#152635): Float rounding on `i586` does not adhere to IEEE 754
# #[cfg(not(all(target_arch = "x86", not(target_feature = "sse"))))] {
# #[cfg(target_has_reliable_f128)] {
let max_exact_int = f128::MAX_EXACT_INTEGER;
assert_eq!(max_exact_int, max_exact_int as f128 as i128);
assert_eq!(max_exact_int + 1, (max_exact_int + 1) as f128 as i128);
assert_ne!(max_exact_int + 2, (max_exact_int + 2) as f128 as i128);

// Beyond `f128::MAX_EXACT_INTEGER`, multiple integers can map to one float value
assert_eq!((max_exact_int + 1) as f128, (max_exact_int + 2) as f128);
# }}
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L303), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L551), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L550), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L309).
