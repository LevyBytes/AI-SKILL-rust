# SVE2: SM4 encryption and key expansion with `svsm4e` and `svsm4ekey`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svsm4e`

```rust
/// SM4 encryption and decryption
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsm4e[_u32])
#[target_feature(enable = "sve,sve2,sve2-sm4")]
pub fn svsm4e_u32(op1: svuint32_t, op2: svuint32_t) -> svuint32_t;
```

## `svsm4ekey`

```rust
/// SM4 key updates
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsm4ekey[_u32])
#[target_feature(enable = "sve,sve2,sve2-sm4")]
pub fn svsm4ekey_u32(op1: svuint32_t, op2: svuint32_t) -> svuint32_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L19030).
