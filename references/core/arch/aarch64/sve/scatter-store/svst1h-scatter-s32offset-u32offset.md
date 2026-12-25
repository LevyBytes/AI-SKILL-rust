# SVE: scattering halfwords by 32-bit vector offsets with `svst1h_scatter_s32offset` and `svst1h_scatter_u32offset`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svst1h_scatter_s32offset`

```rust
/// Truncate to 16 bits and store
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svst1h_scatter_[s32]offset[_s32])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svst1h_scatter_s32offset_s32(
    pg: svbool_t,
    base: *mut i16,
    offsets: svint32_t,
    data: svint32_t,
);

/// Truncate to 16 bits and store
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svst1h_scatter_[s32]offset[_u32])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svst1h_scatter_s32offset_u32(
    pg: svbool_t,
    base: *mut u16,
    offsets: svint32_t,
    data: svuint32_t,
);
```

## `svst1h_scatter_u32offset`

```rust
/// Truncate to 16 bits and store
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svst1h_scatter_[u32]offset[_s32])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svst1h_scatter_u32offset_s32(
    pg: svbool_t,
    base: *mut i16,
    offsets: svuint32_t,
    data: svint32_t,
);

/// Truncate to 16 bits and store
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svst1h_scatter_[u32]offset[_u32])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * This dereferences and accesses the calculated address for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svst1h_scatter_u32offset_u32(
    pg: svbool_t,
    base: *mut u16,
    offsets: svuint32_t,
    data: svuint32_t,
);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L38307).
