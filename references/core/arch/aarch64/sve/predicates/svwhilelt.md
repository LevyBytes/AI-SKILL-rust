# SVE: loop predicates below a limit with `svwhilelt`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svwhilelt` from `i32` and `i64` counters

```rust
/// While incrementing scalar is less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilelt_b8[_s32])
#[target_feature(enable = "sve")]
pub fn svwhilelt_b8_s32(op1: i32, op2: i32) -> svbool_t;

/// While incrementing scalar is less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilelt_b16[_s32])
#[target_feature(enable = "sve")]
pub fn svwhilelt_b16_s32(op1: i32, op2: i32) -> svbool_t;

/// While incrementing scalar is less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilelt_b32[_s32])
#[target_feature(enable = "sve")]
pub fn svwhilelt_b32_s32(op1: i32, op2: i32) -> svbool_t;

/// While incrementing scalar is less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilelt_b64[_s32])
#[target_feature(enable = "sve")]
pub fn svwhilelt_b64_s32(op1: i32, op2: i32) -> svbool_t;

/// While incrementing scalar is less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilelt_b8[_s64])
#[target_feature(enable = "sve")]
pub fn svwhilelt_b8_s64(op1: i64, op2: i64) -> svbool_t;

/// While incrementing scalar is less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilelt_b16[_s64])
#[target_feature(enable = "sve")]
pub fn svwhilelt_b16_s64(op1: i64, op2: i64) -> svbool_t;

/// While incrementing scalar is less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilelt_b32[_s64])
#[target_feature(enable = "sve")]
pub fn svwhilelt_b32_s64(op1: i64, op2: i64) -> svbool_t;

/// While incrementing scalar is less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilelt_b64[_s64])
#[target_feature(enable = "sve")]
pub fn svwhilelt_b64_s64(op1: i64, op2: i64) -> svbool_t;
```

## `svwhilelt` from `u32` and `u64` counters

```rust
/// While incrementing scalar is less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilelt_b8[_u32])
#[target_feature(enable = "sve")]
pub fn svwhilelt_b8_u32(op1: u32, op2: u32) -> svbool_t;

/// While incrementing scalar is less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilelt_b16[_u32])
#[target_feature(enable = "sve")]
pub fn svwhilelt_b16_u32(op1: u32, op2: u32) -> svbool_t;

/// While incrementing scalar is less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilelt_b32[_u32])
#[target_feature(enable = "sve")]
pub fn svwhilelt_b32_u32(op1: u32, op2: u32) -> svbool_t;

/// While incrementing scalar is less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilelt_b64[_u32])
#[target_feature(enable = "sve")]
pub fn svwhilelt_b64_u32(op1: u32, op2: u32) -> svbool_t;

/// While incrementing scalar is less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilelt_b8[_u64])
#[target_feature(enable = "sve")]
pub fn svwhilelt_b8_u64(op1: u64, op2: u64) -> svbool_t;

/// While incrementing scalar is less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilelt_b16[_u64])
#[target_feature(enable = "sve")]
pub fn svwhilelt_b16_u64(op1: u64, op2: u64) -> svbool_t;

/// While incrementing scalar is less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilelt_b32[_u64])
#[target_feature(enable = "sve")]
pub fn svwhilelt_b32_u64(op1: u64, op2: u64) -> svbool_t;

/// While incrementing scalar is less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilelt_b64[_u64])
#[target_feature(enable = "sve")]
pub fn svwhilelt_b64_u64(op1: u64, op2: u64) -> svbool_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L44160).
