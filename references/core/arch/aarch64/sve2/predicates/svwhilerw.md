# SVE2: lanes free of read-after-write conflicts with `svwhilerw`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svwhilerw`

```rust
/// While free of read-after-write conflicts
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilerw[_f32])
/// ## Safety
///   * [`pointer::byte_offset_from`](pointer#method.byte_offset_from) safety constraints must be met for at least the base pointers, `op1` and `op2`.
#[target_feature(enable = "sve,sve2")]
pub unsafe fn svwhilerw_f32(op1: *const f32, op2: *const f32) -> svbool_t;

/// While free of read-after-write conflicts
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilerw[_f64])
/// ## Safety
///   * [`pointer::byte_offset_from`](pointer#method.byte_offset_from) safety constraints must be met for at least the base pointers, `op1` and `op2`.
#[target_feature(enable = "sve,sve2")]
pub unsafe fn svwhilerw_f64(op1: *const f64, op2: *const f64) -> svbool_t;

/// While free of read-after-write conflicts
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilerw[_s8])
/// ## Safety
///   * [`pointer::byte_offset_from`](pointer#method.byte_offset_from) safety constraints must be met for at least the base pointers, `op1` and `op2`.
#[target_feature(enable = "sve,sve2")]
pub unsafe fn svwhilerw_s8(op1: *const i8, op2: *const i8) -> svbool_t;

/// While free of read-after-write conflicts
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilerw[_s16])
/// ## Safety
///   * [`pointer::byte_offset_from`](pointer#method.byte_offset_from) safety constraints must be met for at least the base pointers, `op1` and `op2`.
#[target_feature(enable = "sve,sve2")]
pub unsafe fn svwhilerw_s16(op1: *const i16, op2: *const i16) -> svbool_t;

/// While free of read-after-write conflicts
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilerw[_s32])
/// ## Safety
///   * [`pointer::byte_offset_from`](pointer#method.byte_offset_from) safety constraints must be met for at least the base pointers, `op1` and `op2`.
#[target_feature(enable = "sve,sve2")]
pub unsafe fn svwhilerw_s32(op1: *const i32, op2: *const i32) -> svbool_t;
```

```rust
/// While free of read-after-write conflicts
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilerw[_s64])
/// ## Safety
///   * [`pointer::byte_offset_from`](pointer#method.byte_offset_from) safety constraints must be met for at least the base pointers, `op1` and `op2`.
#[target_feature(enable = "sve,sve2")]
pub unsafe fn svwhilerw_s64(op1: *const i64, op2: *const i64) -> svbool_t;

/// While free of read-after-write conflicts
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilerw[_u8])
/// ## Safety
///   * [`pointer::byte_offset_from`](pointer#method.byte_offset_from) safety constraints must be met for at least the base pointers, `op1` and `op2`.
#[target_feature(enable = "sve,sve2")]
pub unsafe fn svwhilerw_u8(op1: *const u8, op2: *const u8) -> svbool_t;

/// While free of read-after-write conflicts
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilerw[_u16])
/// ## Safety
///   * [`pointer::byte_offset_from`](pointer#method.byte_offset_from) safety constraints must be met for at least the base pointers, `op1` and `op2`.
#[target_feature(enable = "sve,sve2")]
pub unsafe fn svwhilerw_u16(op1: *const u16, op2: *const u16) -> svbool_t;

/// While free of read-after-write conflicts
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilerw[_u32])
/// ## Safety
///   * [`pointer::byte_offset_from`](pointer#method.byte_offset_from) safety constraints must be met for at least the base pointers, `op1` and `op2`.
#[target_feature(enable = "sve,sve2")]
pub unsafe fn svwhilerw_u32(op1: *const u32, op2: *const u32) -> svbool_t;

/// While free of read-after-write conflicts
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwhilerw[_u64])
/// ## Safety
///   * [`pointer::byte_offset_from`](pointer#method.byte_offset_from) safety constraints must be met for at least the base pointers, `op1` and `op2`.
#[target_feature(enable = "sve,sve2")]
pub unsafe fn svwhilerw_u64(op1: *const u64, op2: *const u64) -> svbool_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L23502).
