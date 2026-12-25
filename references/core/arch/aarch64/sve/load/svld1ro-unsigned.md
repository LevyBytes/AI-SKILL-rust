# SVE: loading and replicating 256 bits with `svld1ro` on `u8` to `u64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svld1ro`

```rust
/// Load and replicate 256 bits of data
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld1ro[_u8])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve,f64mm")]
pub unsafe fn svld1ro_u8(pg: svbool_t, base: *const u8) -> svuint8_t;

/// Load and replicate 256 bits of data
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld1ro[_u16])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve,f64mm")]
pub unsafe fn svld1ro_u16(pg: svbool_t, base: *const u16) -> svuint16_t;

/// Load and replicate 256 bits of data
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld1ro[_u32])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve,f64mm")]
pub unsafe fn svld1ro_u32(pg: svbool_t, base: *const u32) -> svuint32_t;

/// Load and replicate 256 bits of data
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svld1ro[_u64])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve,f64mm")]
pub unsafe fn svld1ro_u64(pg: svbool_t, base: *const u64) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L13048).
