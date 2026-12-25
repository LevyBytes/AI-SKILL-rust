# `core::arch::mips` and `core::arch::mips64`: the modules and `break_`

## `core::arch::mips` module

Module `core::arch::mips`. Nightly-only: `stdarch_mips`. Available with `cfg(target_arch = "mips")`.

Platform-specific intrinsics for the `mips` platform.

See the [module documentation](basics-and-cpu-features/arch-module.md) for more details.

## `core::arch::mips64` module

Module `core::arch::mips64`. Nightly-only: `stdarch_mips`. Available with `cfg(target_arch = "mips64")`.

Platform-specific intrinsics for the `mips64` platform.

See the [module documentation](basics-and-cpu-features/arch-module.md) for more details.

## `break_`

```rust
/// Generates the trap instruction `BREAK`
pub unsafe fn break_() -> !;
```

MIPS trap intrinsics, `std::arch::mips` and `mips64`. Nightly-only: `stdarch_mips`.

Source: [`core_arch`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/mod.rs#L241), [`mips`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/mips/mod.rs).
