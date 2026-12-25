# SVE: loading and replicating 256 bits with `svld1ro` on `f32`, `f64` and `s8` to `s64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svld1ro`

```rust
/// Load and replicate 256 bits of data
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld1ro[_f32])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve,f64mm")]
pub unsafe fn svld1ro_f32(pg: svbool_t, base: *const f32) -> svfloat32_t;

/// Load and replicate 256 bits of data
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld1ro[_f64])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve,f64mm")]
pub unsafe fn svld1ro_f64(pg: svbool_t, base: *const f64) -> svfloat64_t;

/// Load and replicate 256 bits of data
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld1ro[_s8])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve,f64mm")]
pub unsafe fn svld1ro_s8(pg: svbool_t, base: *const i8) -> svint8_t;

/// Load and replicate 256 bits of data
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld1ro[_s16])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve,f64mm")]
pub unsafe fn svld1ro_s16(pg: svbool_t, base: *const i16) -> svint16_t;

/// Load and replicate 256 bits of data
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld1ro[_s32])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve,f64mm")]
pub unsafe fn svld1ro_s32(pg: svbool_t, base: *const i32) -> svint32_t;
```

```rust
/// Load and replicate 256 bits of data
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld1ro[_s64])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve,f64mm")]
pub unsafe fn svld1ro_s64(pg: svbool_t, base: *const i64) -> svint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L12952).
