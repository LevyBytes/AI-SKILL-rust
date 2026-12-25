# SVE: doubleword addresses from bases and indices with `svadrd`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svadrd_u32base_s32index`

```rust
/// Compute vector addresses for 64-bit data
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svadrd[_u32base]_[s32]index)
#[target_feature(enable = "sve")]
pub fn svadrd_u32base_s32index(bases: svuint32_t, indices: svint32_t) -> svuint32_t;
```

## `svadrd_u32base_u32index`

```rust
/// Compute vector addresses for 64-bit data
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svadrd[_u32base]_[u32]index)
#[target_feature(enable = "sve")]
pub fn svadrd_u32base_u32index(bases: svuint32_t, indices: svuint32_t) -> svuint32_t;
```

## `svadrd_u64base_s64index`

```rust
/// Compute vector addresses for 64-bit data
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svadrd[_u64base]_[s64]index)
#[target_feature(enable = "sve")]
pub fn svadrd_u64base_s64index(bases: svuint64_t, indices: svint64_t) -> svuint64_t;
```

## `svadrd_u64base_u64index`

```rust
/// Compute vector addresses for 64-bit data
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svadrd[_u64base]_[u64]index)
#[target_feature(enable = "sve")]
pub fn svadrd_u64base_u64index(bases: svuint64_t, indices: svuint64_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L1708).
