# Vendor intrinsics: basics and CPU feature detection

- Open when deciding whether code should call vendor intrinsics at all, and which architecture and CPU guarantees each call needs. [`core::arch`: what vendor intrinsics are, what they are for and what makes a call sound](arch-module.md).
- Open when a build may assume a feature such as AVX2, through `#[cfg(target_feature)]`, `-C target-feature` or `-C target-cpu`. [`core::arch`: choosing CPU features at compile time](static-cpu-feature-detection.md).
- Open when one portable binary should pick a faster function on CPUs that support it, with `is_x86_feature_detected!` and `#[target_feature]`. [`core::arch`: choosing CPU features at run time](dynamic-cpu-feature-detection.md).
- Open when code relies on NaN bit patterns, the floating-point status register, rounding modes or streaming stores. [`core::arch`: where intrinsics differ from their hardware instructions](differences-from-hardware-behavior.md).
- Open when starting a vectorized function, by letting the compiler vectorize a loop or by calling intrinsics for hex encoding. [`core::arch`: SIMD examples with AVX2 and SSE4.1](simd-examples.md).
- Open when looking for the module page of a target such as `aarch64`, `wasm32` or `s390x`. [`core::arch`: list of architecture modules](other-architectures.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
