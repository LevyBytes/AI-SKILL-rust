# Available features on `x86` or `x86_64`

## Available features

r[attributes.codegen.target_feature.availability]

The following is a list of the available feature names.

## `x86` or `x86_64`

r[attributes.codegen.target_feature.x86]

Executing code with unsupported features is undefined behavior on this platform.
Hence on this platform use of `#[target_feature]` functions follows the
[above restrictions](the-target-feature-attribute.md).

Feature     | Implicitly Enables | Description
------------|--------------------|-------------------
`adx`       |          | [ADX](https://en.wikipedia.org/wiki/Intel_ADX) --- Multi-Precision Add-Carry Instruction Extensions
`aes`       | `sse2`   | [AES](https://en.wikipedia.org/wiki/AES_instruction_set) --- Advanced Encryption Standard
`avx`       | `sse4.2` | [AVX](https://en.wikipedia.org/wiki/Advanced_Vector_Extensions) --- Advanced Vector Extensions
`avx2`      | `avx`    | [AVX2](https://en.wikipedia.org/wiki/Advanced_Vector_Extensions#AVX2) --- Advanced Vector Extensions 2
`avx512bf16`        | `avx512bw`           | [AVX512-BF16](https://en.wikipedia.org/wiki/AVX-512#BF16) --- Advanced Vector Extensions 512-bit - Bfloat16 Extensions
`avx512bitalg`      | `avx512bw`           | [AVX512-BITALG](https://en.wikipedia.org/wiki/AVX-512#VPOPCNTDQ_and_BITALG) --- Advanced Vector Extensions 512-bit - Bit Algorithms
`avx512bw`          | `avx512f`            | [AVX512-BW](https://en.wikipedia.org/wiki/AVX-512#BW,_DQ_and_VBMI) --- Advanced Vector Extensions 512-bit - Byte and Word Instructions
`avx512cd`          | `avx512f`            | [AVX512-CD](https://en.wikipedia.org/wiki/AVX-512#Conflict_detection) --- Advanced Vector Extensions 512-bit - Conflict Detection Instructions
`avx512dq`          | `avx512f`            | [AVX512-DQ](https://en.wikipedia.org/wiki/AVX-512#BW,_DQ_and_VBMI) --- Advanced Vector Extensions 512-bit - Doubleword and Quadword Instructions
`avx512f`           | `avx2`, `fma`, `f16c`| [AVX512-F](https://en.wikipedia.org/wiki/AVX-512) --- Advanced Vector Extensions 512-bit - Foundation
`avx512fp16`        | `avx512bw`           | [AVX512-FP16](https://en.wikipedia.org/wiki/AVX-512#FP16) --- Advanced Vector Extensions 512-bit - Float16 Extensions
`avx512ifma`        | `avx512f`            | [AVX512-IFMA](https://en.wikipedia.org/wiki/AVX-512#IFMA) --- Advanced Vector Extensions 512-bit - Integer Fused Multiply Add
`avx512vbmi`        | `avx512bw`           | [AVX512-VBMI](https://en.wikipedia.org/wiki/AVX-512#BW,_DQ_and_VBMI) --- Advanced Vector Extensions 512-bit - Vector Byte Manipulation Instructions
`avx512vbmi2`       | `avx512bw`           | [AVX512-VBMI2](https://en.wikipedia.org/wiki/AVX-512#VBMI2) --- Advanced Vector Extensions 512-bit - Vector Byte Manipulation Instructions 2
`avx512vl`          | `avx512f`            | [AVX512-VL](https://en.wikipedia.org/wiki/AVX-512) --- Advanced Vector Extensions 512-bit - Vector Length Extensions
`avx512vnni`        | `avx512f`            | [AVX512-VNNI](https://en.wikipedia.org/wiki/AVX-512#VNNI) --- Advanced Vector Extensions 512-bit - Vector Neural Network Instructions
`avx512vp2intersect`| `avx512f`            | [AVX512-VP2INTERSECT](https://en.wikipedia.org/wiki/AVX-512#VP2INTERSECT) --- Advanced Vector Extensions 512-bit - Vector Pair Intersection to a Pair of Mask Registers
`avx512vpopcntdq`   | `avx512f`            | [AVX512-VPOPCNTDQ](https://en.wikipedia.org/wiki/AVX-512#VPOPCNTDQ_and_BITALG) --- Advanced Vector Extensions 512-bit - Vector Population Count Instruction
`avxifma`           | `avx2`               | [AVX-IFMA](https://en.wikipedia.org/wiki/Advanced_Vector_Extensions#AVX-VNNI,_AVX-IFMA) --- Advanced Vector Extensions - Integer Fused Multiply Add
`avxneconvert`      | `avx2`               | [AVX-NE-CONVERT](https://en.wikipedia.org/wiki/Advanced_Vector_Extensions#AVX-VNNI,_AVX-IFMA) --- Advanced Vector Extensions - No-Exception Floating-Point conversion Instructions
`avxvnni`           | `avx2`               | [AVX-VNNI](https://en.wikipedia.org/wiki/Advanced_Vector_Extensions#AVX-VNNI,_AVX-IFMA) --- Advanced Vector Extensions - Vector Neural Network Instructions
`avxvnniint16`      | `avx2`               | [AVX-VNNI-INT16](https://en.wikipedia.org/wiki/Advanced_Vector_Extensions#AVX-VNNI,_AVX-IFMA) --- Advanced Vector Extensions - Vector Neural Network Instructions with 16-bit Integers
`avxvnniint8`       | `avx2`               | [AVX-VNNI-INT8](https://en.wikipedia.org/wiki/Advanced_Vector_Extensions#AVX-VNNI,_AVX-IFMA) --- Advanced Vector Extensions - Vector Neural Network Instructions with 8-bit Integers
`bmi1`      |          | [BMI1](https://en.wikipedia.org/wiki/Bit_Manipulation_Instruction_Sets) --- Bit Manipulation Instruction Sets
`bmi2`      |          | [BMI2](https://en.wikipedia.org/wiki/Bit_Manipulation_Instruction_Sets#BMI2) --- Bit Manipulation Instruction Sets 2
`cmpxchg16b`|          | [`cmpxchg16b`](https://www.felixcloutier.com/x86/cmpxchg8b:cmpxchg16b) --- Compares and exchange 16 bytes (128 bits) of data atomically
`f16c`      | `avx`    | [F16C](https://en.wikipedia.org/wiki/F16C) --- 16-bit floating point conversion instructions
`fma`       | `avx`    | [FMA3](https://en.wikipedia.org/wiki/FMA_instruction_set) --- Three-operand fused multiply-add
`fxsr`      |          | [`fxsave`](https://www.felixcloutier.com/x86/fxsave) and [`fxrstor`](https://www.felixcloutier.com/x86/fxrstor) --- Save and restore x87 FPU, MMX Technology, and SSE State
`gfni`      | `sse2`   | [GFNI](https://en.wikipedia.org/wiki/AVX-512#GFNI) --- Galois Field New Instructions
`kl`        | `sse2`   | [KEYLOCKER](https://en.wikipedia.org/wiki/List_of_x86_cryptographic_instructions#Intel_Key_Locker_instructions) --- Intel Key Locker Instructions
`lzcnt`     |          | [`lzcnt`](https://www.felixcloutier.com/x86/lzcnt) --- Leading zeros count
`movbe`     |          | [`movbe`](https://www.felixcloutier.com/x86/movbe) --- Move data after swapping bytes
`pclmulqdq` | `sse2`   | [`pclmulqdq`](https://www.felixcloutier.com/x86/pclmulqdq) --- Packed carry-less multiplication quadword
`popcnt`    |          | [`popcnt`](https://www.felixcloutier.com/x86/popcnt) --- Count of bits set to 1
`rdrand`    |          | [`rdrand`](https://en.wikipedia.org/wiki/RdRand) --- Read random number
`rdseed`    |          | [`rdseed`](https://en.wikipedia.org/wiki/RdRand) --- Read random seed
`sha`       | `sse2`   | [SHA](https://en.wikipedia.org/wiki/Intel_SHA_extensions) --- Secure Hash Algorithm
`sha512`    | `avx2`   | [SHA512](https://en.wikipedia.org/wiki/Intel_SHA_extensions) --- Secure Hash Algorithm with 512-bit digest
`sm3`       | `avx`    | [SM3](https://en.wikipedia.org/wiki/List_of_x86_cryptographic_instructions#Intel_SHA_and_SM3_instructions) --- ShangMi 3 Hash Algorithm
`sm4`       | `avx2`   | [SM4](https://en.wikipedia.org/wiki/List_of_x86_cryptographic_instructions#Intel_SHA_and_SM3_instructions) --- ShangMi 4 Cipher Algorithm
`sse`       |          | [SSE](https://en.wikipedia.org/wiki/Streaming_SIMD_Extensions) --- Streaming SIMD Extensions
`sse2`      | `sse`    | [SSE2](https://en.wikipedia.org/wiki/SSE2) --- Streaming SIMD Extensions 2
`sse3`      | `sse2`   | [SSE3](https://en.wikipedia.org/wiki/SSE3) --- Streaming SIMD Extensions 3
`sse4.1`    | `ssse3`  | [SSE4.1](https://en.wikipedia.org/wiki/SSE4#SSE4.1) --- Streaming SIMD Extensions 4.1
`sse4.2`    | `sse4.1` | [SSE4.2](https://en.wikipedia.org/wiki/SSE4#SSE4.2) --- Streaming SIMD Extensions 4.2
`sse4a`     | `sse3`   | [SSE4a](https://en.wikipedia.org/wiki/SSE4#SSE4a) --- Streaming SIMD Extensions 4a
`ssse3`     | `sse3`   | [SSSE3](https://en.wikipedia.org/wiki/SSSE3) --- Supplemental Streaming SIMD Extensions 3
`tbm`       |          | [TBM](<https:/en.wikipedia.org/wiki/X86_Bit_manipulation_instruction_set#TBM_(Trailing_Bit_Manipulation)>) --- Trailing Bit Manipulation
`vaes`      | `avx2`, `aes`     | [VAES](https://en.wikipedia.org/wiki/AVX-512#VAES) --- Vector AES Instructions
`vpclmulqdq`| `avx`, `pclmulqdq`| [VPCLMULQDQ](https://en.wikipedia.org/wiki/AVX-512#VPCLMULQDQ) --- Vector Carry-less multiplication of Quadwords
`widekl`    | `kl`     | [KEYLOCKER_WIDE](https://en.wikipedia.org/wiki/List_of_x86_cryptographic_instructions#Intel_Key_Locker_instructions) --- Intel Wide Keylocker Instructions
`xsave`     |          | [`xsave`](https://www.felixcloutier.com/x86/xsave) --- Save processor extended states
`xsavec`    |          | [`xsavec`](https://www.felixcloutier.com/x86/xsavec) --- Save processor extended states with compaction
`xsaveopt`  |          | [`xsaveopt`](https://www.felixcloutier.com/x86/xsaveopt) --- Save processor extended states optimized
`xsaves`    |          | [`xsaves`](https://www.felixcloutier.com/x86/xsaves) --- Save processor extended states supervisor

Source: [`codegen`](https://doc.rust-lang.org/1.100.1/reference/attributes/codegen.html#available-features).
