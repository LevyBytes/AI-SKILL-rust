# SVE: four-element structure loads with `svld4` on `f32`, `f64` and `s8` to `s64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svld4`

```rust
/// Load four-element tuples into four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld4[_f32])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld4_f32(pg: svbool_t, base: *const f32) -> svfloat32x4_t;

/// Load four-element tuples into four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld4[_f64])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld4_f64(pg: svbool_t, base: *const f64) -> svfloat64x4_t;

/// Load four-element tuples into four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld4[_s8])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld4_s8(pg: svbool_t, base: *const i8) -> svint8x4_t;

/// Load four-element tuples into four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld4[_s16])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld4_s16(pg: svbool_t, base: *const i16) -> svint16x4_t;

/// Load four-element tuples into four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld4[_s32])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld4_s32(pg: svbool_t, base: *const i32) -> svint32x4_t;
```

```rust
/// Load four-element tuples into four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld4[_s64])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld4_s64(pg: svbool_t, base: *const i64) -> svint64x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L16687).
