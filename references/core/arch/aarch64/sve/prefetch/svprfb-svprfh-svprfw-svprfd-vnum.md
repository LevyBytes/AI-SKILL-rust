# SVE: prefetches at a vector-length displacement with `svprfb_vnum`, `svprfh_vnum`, `svprfw_vnum` and `svprfd_vnum`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svprfb_vnum`

```rust
/// Prefetch bytes
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfb_vnum)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`). In particular, note that `vnum` is scaled by the vector length, `VL`, which is not known at compile time.
#[target_feature(enable = "sve")]
pub unsafe fn svprfb_vnum<const OP: svprfop, T>(pg: svbool_t, base: *const T, vnum: i64);
```

## `svprfh_vnum`

```rust
/// Prefetch halfwords
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfh_vnum)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`). In particular, note that `vnum` is scaled by the vector length, `VL`, which is not known at compile time.
#[target_feature(enable = "sve")]
pub unsafe fn svprfh_vnum<const OP: svprfop, T>(pg: svbool_t, base: *const T, vnum: i64);
```

## `svprfw_vnum`

```rust
/// Prefetch words
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfw_vnum)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`). In particular, note that `vnum` is scaled by the vector length, `VL`, which is not known at compile time.
#[target_feature(enable = "sve")]
pub unsafe fn svprfw_vnum<const OP: svprfop, T>(pg: svbool_t, base: *const T, vnum: i64);
```

## `svprfd_vnum`

```rust
/// Prefetch doublewords
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfd_vnum)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`). In particular, note that `vnum` is scaled by the vector length, `VL`, which is not known at compile time.
#[target_feature(enable = "sve")]
pub unsafe fn svprfd_vnum<const OP: svprfop, T>(pg: svbool_t, base: *const T, vnum: i64);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L31772).
