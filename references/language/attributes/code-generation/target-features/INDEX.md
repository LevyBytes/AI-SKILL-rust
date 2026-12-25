# `target_feature` and the feature names of each architecture

- Open when calling or defining a function with `enable = "..."` and safety, inlining or function pointer coercion is in question. [The `target_feature` attribute](the-target-feature-attribute.md).
- Open when enabling SSE, AVX, AVX-512, AES or BMI code and the exact name or its implied features are needed. [Available features on `x86` or `x86_64`](x86-and-x86-64-features.md).
- Open when enabling NEON, SVE, crypto or atomics code for 64-bit ARM and the exact feature name is needed. [Available features on `aarch64`](aarch64.md).
- Open when enabling LSX, LASX or other extensions for LoongArch processors. [Available features on `loongarch`](loongarch.md).
- Open when enabling a RISC-V extension such as the bit-manipulation or crypto sets by its feature name. [Available features on `riscv32` or `riscv64`](riscv32-and-riscv64.md).
- Open when enabling SIMD or other WebAssembly proposals, where such functions can be called safely. [Available features on `wasm32` or `wasm64`](wasm32-and-wasm64.md).
- Open when enabling vector or other z/Architecture facilities and the exact feature name is needed. [Available features on `s390x`](s390x.md).
- Open when code must test whether the CPU supports a feature, or when features are set for a whole crate with `-C target-feature`. [Additional information: detecting enabled features at compile time and run time](detecting-enabled-features.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
