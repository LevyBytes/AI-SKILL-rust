# SVE: prefetching bytes by vector offsets with `svprfb_gather_s32offset`, `svprfb_gather_u32offset`, `svprfb_gather_s64offset` and `svprfb_gather_u64offset`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svprfb_gather_s32offset`

```rust
/// Prefetch bytes
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfb_gather_[s32]offset)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svprfb_gather_s32offset<const OP: svprfop, T>(
    pg: svbool_t,
    base: *const T,
    offsets: svint32_t,
);
```

## `svprfb_gather_u32offset`

```rust
/// Prefetch bytes
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfb_gather_[u32]offset)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svprfb_gather_u32offset<const OP: svprfop, T>(
    pg: svbool_t,
    base: *const T,
    offsets: svuint32_t,
);
```

## `svprfb_gather_s64offset`

```rust
/// Prefetch bytes
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfb_gather_[s64]offset)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svprfb_gather_s64offset<const OP: svprfop, T>(
    pg: svbool_t,
    base: *const T,
    offsets: svint64_t,
);
```

## `svprfb_gather_u64offset`

```rust
/// Prefetch bytes
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfb_gather_[u64]offset)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svprfb_gather_u64offset<const OP: svprfop, T>(
    pg: svbool_t,
    base: *const T,
    offsets: svuint64_t,
);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L30992).
