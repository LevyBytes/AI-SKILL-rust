# SVE: three-element structure loads with `svld3` on `f32`, `f64` and `s8` to `s64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svld3`

```rust
/// Load three-element tuples into three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld3[_f32])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld3_f32(pg: svbool_t, base: *const f32) -> svfloat32x3_t;

/// Load three-element tuples into three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld3[_f64])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld3_f64(pg: svbool_t, base: *const f64) -> svfloat64x3_t;

/// Load three-element tuples into three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld3[_s8])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld3_s8(pg: svbool_t, base: *const i8) -> svint8x3_t;

/// Load three-element tuples into three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld3[_s16])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld3_s16(pg: svbool_t, base: *const i16) -> svint16x3_t;

/// Load three-element tuples into three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld3[_s32])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld3_s32(pg: svbool_t, base: *const i32) -> svint32x3_t;
```

```rust
/// Load three-element tuples into three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld3[_s64])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svld3_s64(pg: svbool_t, base: *const i64) -> svint64x3_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L16405).
