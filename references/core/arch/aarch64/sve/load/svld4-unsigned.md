# SVE: four-element structure loads with `svld4` on `u8` to `u64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svld4`

```rust
/// Load four-element tuples into four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld4[_u8])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld4_u8(pg: svbool_t, base: *const u8) -> svuint8x4_t;

/// Load four-element tuples into four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld4[_u16])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld4_u16(pg: svbool_t, base: *const u16) -> svuint16x4_t;

/// Load four-element tuples into four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld4[_u32])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld4_u32(pg: svbool_t, base: *const u32) -> svuint32x4_t;

/// Load four-element tuples into four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld4[_u64])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld4_u64(pg: svbool_t, base: *const u64) -> svuint64x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L16801).
