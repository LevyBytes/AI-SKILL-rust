# SVE: prefetching words by vector indices with `svprfw_gather_s32index`, `svprfw_gather_u32index`, `svprfw_gather_s64index` and `svprfw_gather_u64index`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svprfw_gather_s32index`

```rust
/// Prefetch words
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfw_gather_[s32]index)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svprfw_gather_s32index<const OP: svprfop, T>(
    pg: svbool_t,
    base: *const T,
    indices: svint32_t,
);
```

## `svprfw_gather_u32index`

```rust
/// Prefetch words
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfw_gather_[u32]index)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svprfw_gather_u32index<const OP: svprfop, T>(
    pg: svbool_t,
    base: *const T,
    indices: svuint32_t,
);
```

## `svprfw_gather_s64index`

```rust
/// Prefetch words
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfw_gather_[s64]index)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svprfw_gather_s64index<const OP: svprfop, T>(
    pg: svbool_t,
    base: *const T,
    indices: svint64_t,
);
```

## `svprfw_gather_u64index`

```rust
/// Prefetch words
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfw_gather_[u64]index)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svprfw_gather_u64index<const OP: svprfop, T>(
    pg: svbool_t,
    base: *const T,
    indices: svuint64_t,
);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L31056).
