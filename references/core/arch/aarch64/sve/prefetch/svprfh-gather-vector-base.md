# SVE: prefetching halfwords at a vector of addresses with `svprfh_gather_u32base`, `svprfh_gather_u64base`, `svprfh_gather_u32base_index` and `svprfh_gather_u64base_index`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svprfh_gather_u32base`

```rust
/// Prefetch halfwords
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfh_gather[_u32base])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * Addresses passed in `bases` lack provenance, so this is similar to using a `usize as ptr` cast (or [`core::ptr::with_exposed_provenance`]) on each lane before  using it.
#[target_feature(enable = "sve")]
pub unsafe fn svprfh_gather_u32base<const OP: svprfop>(pg: svbool_t, bases: svuint32_t);
```

## `svprfh_gather_u64base`

```rust
/// Prefetch halfwords
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfh_gather[_u64base])
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * Addresses passed in `bases` lack provenance, so this is similar to using a `usize as ptr` cast (or [`core::ptr::with_exposed_provenance`]) on each lane before  using it.
#[target_feature(enable = "sve")]
pub unsafe fn svprfh_gather_u64base<const OP: svprfop>(pg: svbool_t, bases: svuint64_t);
```

## `svprfh_gather_u32base_index`

```rust
/// Prefetch halfwords
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfh_gather[_u32base]_index)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * Addresses passed in `bases` lack provenance, so this is similar to using a `usize as ptr` cast (or [`core::ptr::with_exposed_provenance`]) on each lane before  using it.
#[target_feature(enable = "sve")]
pub unsafe fn svprfh_gather_u32base_index<const OP: svprfop>(
    pg: svbool_t,
    bases: svuint32_t,
    index: i64,
);
```

## `svprfh_gather_u64base_index`

```rust
/// Prefetch halfwords
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfh_gather[_u64base]_index)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
///   * Addresses passed in `bases` lack provenance, so this is similar to using a `usize as ptr` cast (or [`core::ptr::with_exposed_provenance`]) on each lane before  using it.
#[target_feature(enable = "sve")]
pub unsafe fn svprfh_gather_u64base_index<const OP: svprfop>(
    pg: svbool_t,
    bases: svuint64_t,
    index: i64,
);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L31456).
