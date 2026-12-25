# SVE: contiguous prefetches with `svprfb`, `svprfh`, `svprfw` and `svprfd`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svprfb`

```rust
/// Prefetch bytes
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfb)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svprfb<const OP: svprfop, T>(pg: svbool_t, base: *const T);
```

## `svprfh`

```rust
/// Prefetch halfwords
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfh)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svprfh<const OP: svprfop, T>(pg: svbool_t, base: *const T);
```

## `svprfw`

```rust
/// Prefetch words
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfw)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svprfw<const OP: svprfop, T>(pg: svbool_t, base: *const T);
```

## `svprfd`

```rust
/// Prefetch doublewords
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svprfd)
/// ## Safety
///   * [`pointer::offset`](pointer#method.offset) safety constraints must be met for the address calculation for each active element (governed by `pg`).
#[target_feature(enable = "sve")]
pub unsafe fn svprfd<const OP: svprfop, T>(pg: svbool_t, base: *const T);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L30932).
