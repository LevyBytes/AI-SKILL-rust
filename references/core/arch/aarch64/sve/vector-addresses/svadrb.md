# SVE: byte addresses from bases and offsets with `svadrb`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svadrb_u32base_s32offset`

```rust
/// Compute vector addresses for 8-bit data
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svadrb[_u32base]_[s32]offset)
#[target_feature(enable = "sve")]
pub fn svadrb_u32base_s32offset(bases: svuint32_t, offsets: svint32_t) -> svuint32_t;
```

## `svadrb_u32base_u32offset`

```rust
/// Compute vector addresses for 8-bit data
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svadrb[_u32base]_[u32]offset)
#[target_feature(enable = "sve")]
pub fn svadrb_u32base_u32offset(bases: svuint32_t, offsets: svuint32_t) -> svuint32_t;
```

## `svadrb_u64base_s64offset`

```rust
/// Compute vector addresses for 8-bit data
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svadrb[_u64base]_[s64]offset)
#[target_feature(enable = "sve")]
pub fn svadrb_u64base_s64offset(bases: svuint64_t, offsets: svint64_t) -> svuint64_t;
```

## `svadrb_u64base_u64offset`

```rust
/// Compute vector addresses for 8-bit data
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svadrb[_u64base]_[u64]offset)
#[target_feature(enable = "sve")]
pub fn svadrb_u64base_u64offset(bases: svuint64_t, offsets: svuint64_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L1669).
