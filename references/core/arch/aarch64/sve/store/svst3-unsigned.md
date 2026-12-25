# SVE: three-element structure stores with `svst3` on `u8` to `u64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svst3`

```rust
/// Store three vectors into three-element tuples
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svst3[_u8])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svst3_u8(pg: svbool_t, base: *mut u8, data: svuint8x3_t);

/// Store three vectors into three-element tuples
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svst3[_u16])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svst3_u16(pg: svbool_t, base: *mut u16, data: svuint16x3_t);

/// Store three vectors into three-element tuples
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svst3[_u32])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svst3_u32(pg: svbool_t, base: *mut u32, data: svuint32x3_t);

/// Store three vectors into three-element tuples
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svst3[_u64])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svst3_u64(pg: svbool_t, base: *mut u64, data: svuint64x3_t);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L40102).
