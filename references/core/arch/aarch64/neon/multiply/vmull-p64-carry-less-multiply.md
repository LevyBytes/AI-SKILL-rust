# AArch64 NEON `vmull_p64`: polynomial multiply of two `p64` values to `p128`

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmull`

```rust
/// Polynomial multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_p64)
#[target_feature(enable = "neon,aes")]
pub fn vmull_p64(a: u64, b: u64) -> u128;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L13710).
