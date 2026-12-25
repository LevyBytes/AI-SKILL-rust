# SVE: zero-extending byte loads with `svld1ub`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svld1ub`

```rust
/// Load 8-bit data and zero-extend
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld1ub_s16)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld1ub_s16(pg: svbool_t, base: *const u8) -> svint16_t;

/// Load 8-bit data and zero-extend
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld1ub_s32)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld1ub_s32(pg: svbool_t, base: *const u8) -> svint32_t;

/// Load 8-bit data and zero-extend
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld1ub_s64)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld1ub_s64(pg: svbool_t, base: *const u8) -> svint64_t;

/// Load 8-bit data and zero-extend
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld1ub_u16)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld1ub_u16(pg: svbool_t, base: *const u8) -> svuint16_t;

/// Load 8-bit data and zero-extend
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld1ub_u32)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld1ub_u32(pg: svbool_t, base: *const u8) -> svuint32_t;
```

```rust
/// Load 8-bit data and zero-extend
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld1ub_u64)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld1ub_u64(pg: svbool_t, base: *const u8) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L15452).
