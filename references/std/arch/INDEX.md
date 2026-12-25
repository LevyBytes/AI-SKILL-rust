# `std::arch` module: using vendor intrinsics safely

- Open when an item of `std::arch` is not listed here because `core` defines it, such as `core::arch::hexagon`, `core::arch::return_address!` and `core::arch::mips`. [`core::arch`](../../core/arch/INDEX.md).
- Open when deciding whether to call vendor intrinsics directly, or asking why these calls are `unsafe` and not portable. [`std::arch` module: overview, portability and ergonomics](module-overview-and-ergonomics.md).
- Open when a SIMD function should be compiled only when `cfg(target_feature)` or `-C target-feature` enables it. [`std::arch`: choosing CPU features at compile time](static-cpu-feature-detection.md).
- Open when one portable binary should call an AVX2 version only on processors that have it. [`std::arch`: choosing CPU features at run time](dynamic-cpu-feature-detection.md).
- Open when an intrinsic treats NaN, the rounding mode or streaming stores unlike its instruction. [`std::arch`: differences from pure hardware behavior](differences-from-pure-hardware-behavior.md).
- Open when finding the module that holds the intrinsics of x86, Arm, RISC-V, PowerPC or another target. [`std::arch`: modules of the supported architectures](other-architectures.md).
- Open when compiling a plain loop so that LLVM vectorizes it for AVX2, or writing a function with manual intrinsics. [`std::arch`: auto-vectorization and SSE4.1 hexadecimal encoding examples](examples.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
