# SVE2: polynomial multiplication of bytes with `svpmul`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svpmul`

```rust
/// Polynomial multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmul[_u8])
#[target_feature(enable = "sve,sve2")]
pub fn svpmul_u8(op1: svuint8_t, op2: svuint8_t) -> svuint8_t;

/// Polynomial multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmul[_n_u8])
#[target_feature(enable = "sve,sve2")]
pub fn svpmul_n_u8(op1: svuint8_t, op2: u8) -> svuint8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L10913).
