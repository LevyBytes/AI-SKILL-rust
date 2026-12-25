# SVE: two-element structure loads with `svld2` on `u8` to `u64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svld2`

```rust
/// Load two-element tuples into two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld2[_u8])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld2_u8(pg: svbool_t, base: *const u8) -> svuint8x2_t;

/// Load two-element tuples into two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld2[_u16])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld2_u16(pg: svbool_t, base: *const u16) -> svuint16x2_t;

/// Load two-element tuples into two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld2[_u32])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld2_u32(pg: svbool_t, base: *const u32) -> svuint32x2_t;

/// Load two-element tuples into two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld2[_u64])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld2_u64(pg: svbool_t, base: *const u64) -> svuint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L16237).
