# SVE: two-element structure stores with `svst2` on `f32`, `f64` and `s8` to `s64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svst2`

```rust
/// Store two vectors into two-element tuples
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svst2[_f32])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svst2_f32(pg: svbool_t, base: *mut f32, data: svfloat32x2_t);

/// Store two vectors into two-element tuples
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svst2[_f64])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svst2_f64(pg: svbool_t, base: *mut f64, data: svfloat64x2_t);

/// Store two vectors into two-element tuples
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svst2[_s8])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svst2_s8(pg: svbool_t, base: *mut i8, data: svint8x2_t);

/// Store two vectors into two-element tuples
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svst2[_s16])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svst2_s16(pg: svbool_t, base: *mut i16, data: svint16x2_t);

/// Store two vectors into two-element tuples
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svst2[_s32])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svst2_s32(pg: svbool_t, base: *mut i32, data: svint32x2_t);
```

```rust
/// Store two vectors into two-element tuples
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svst2[_s64])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svst2_s64(pg: svbool_t, base: *mut i64, data: svint64x2_t);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L39651).
