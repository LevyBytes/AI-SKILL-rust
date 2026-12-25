# Arm intrinsics, with the NEON set that AArch64 shares

- Open when Arm or AArch64 code calls a NEON intrinsic that exists on both platforms, such as `vaddq_f32`, `vld1q_dup_u8`, `vmlal_s16` or `vshlq_n_u32`. [NEON intrinsics shared by Arm and AArch64](neon/INDEX.md).
- Open when a signature in `std::arch::arm` or the shared NEON set takes a vector or a tuple of vectors such as `int8x16_t` or `uint8x8x4_t`. [Arm vector types](types/INDEX.md).
- Open when Arm code multiplies 16-bit halves of 32-bit registers, accumulates such products, or needs saturating 32-bit addition that sets the Q flag. [Arm DSP intrinsics](dsp/INDEX.md).
- Open when Arm code works on four bytes or two halfwords packed in one 32-bit register. [Armv6 SIMD32 intrinsics](simd32/INDEX.md).
- Open when an Arm core should sleep until an interrupt or event, wake other cores, or mark a spin loop. [Arm hints: `__wfi`, `__wfe`, `__sev`, `__sevl`, `__yield` and `__nop`](hints-wfi-wfe-sev-yield-and-nop.md).
- Open when choosing what to use from `core::arch::arm`: platform-specific intrinsics for the `arm` platform. [`core::arch::arm` module](arm-module.md).
- Open when a signed 32-bit value must be clamped to a signed or unsigned range of a constant number of bits. [Arm `__ssat` and `__usat`: saturating an `i32` to a chosen bit width](ssat-and-usat-saturate-to-bit-width.md).
- Open when Arm or AArch64 code must order memory accesses, wait until they complete, or refetch instructions after modifying code. [Arm memory barriers: `__dmb`, `__dsb` and `__isb`](memory-barriers-dmb-dsb-isb.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
