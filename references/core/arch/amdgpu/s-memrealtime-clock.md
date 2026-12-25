# AMD GPU real-time clock: `s_memrealtime`

AMD GPU intrinsics, `std::arch::amdgpu`. Nightly-only: `stdarch_amdgpu`.

## `s_memrealtime`

```rust
/// Measures time based on a fixed frequency.
///
/// Provides a real-time clock counter that runs at constant speed (typically 100 MHz) independent of ALU clock speeds.
/// The clock is consistent across the chip, so can be used for measuring between different wavefronts.
pub fn s_memrealtime() -> u64;
```

Source: [`amdgpu`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/amdgpu/mod.rs#L699).
