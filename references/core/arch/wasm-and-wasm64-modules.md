# `core::arch::wasm` and `core::arch::wasm64` modules

## `core::arch::wasm` module

Module `core::arch::wasm`. Nightly-only: `simd_wasm64`. Available with `cfg(target_family = "wasm")`.

Platform-specific intrinsics for the `wasm` target family.

See the [module documentation](basics-and-cpu-features/arch-module.md) for more details.

## `core::arch::wasm64` module

Module `core::arch::wasm64`. Nightly-only: `simd_wasm64`. Available with `cfg(target_arch = "wasm64")`.

Platform-specific intrinsics for the `wasm64` platform.

See the [module documentation](basics-and-cpu-features/arch-module.md) for more details.

Source: [`core_arch`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/mod.rs#L230).
