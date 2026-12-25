# SVE: prefetching doublewords by vector indices with `svprfd_gather_s32index`, `svprfd_gather_u32index`, `svprfd_gather_s64index` and `svprfd_gather_u64index`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svprfd_gather_s32index`

```rust
/// Prefetch doublewords
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfd_gather_[s32]index)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svprfd_gather_s32index<const OP: svprfop, T>(
    pg: svbool_t,
    base: *const T,
    indices: svint32_t,
);
```

## `svprfd_gather_u32index`

```rust
/// Prefetch doublewords
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfd_gather_[u32]index)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svprfd_gather_u32index<const OP: svprfop, T>(
    pg: svbool_t,
    base: *const T,
    indices: svuint32_t,
);
```

## `svprfd_gather_s64index`

```rust
/// Prefetch doublewords
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfd_gather_[s64]index)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svprfd_gather_s64index<const OP: svprfop, T>(
    pg: svbool_t,
    base: *const T,
    indices: svint64_t,
);
```

## `svprfd_gather_u64index`

```rust
/// Prefetch doublewords
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfd_gather_[u64]index)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svprfd_gather_u64index<const OP: svprfop, T>(
    pg: svbool_t,
    base: *const T,
    indices: svuint64_t,
);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L31088).
