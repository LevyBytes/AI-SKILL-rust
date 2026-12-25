# x86 and x86-64 vector and mask types

- Open when declaring or debugging SSE2 integer data, or asking how its lanes are interpreted. [`__m128i`: 128-bit integer vector](m128i.md).
- Open when declaring or debugging SSE single-precision data. [`__m128`: four `f32` values](m128.md).
- Open when declaring or debugging SSE2 double-precision data. [`__m128d`: two `f64` values](m128d.md).
- Open when declaring or debugging AVX integer data, or asking how its lanes are interpreted. [`__m256i`: 256-bit integer vector](m256i.md).
- Open when declaring or debugging AVX single-precision data. [`__m256`: eight `f32` values](m256.md).
- Open when declaring or debugging AVX double-precision data. [`__m256d`: four `f64` values](m256d.md).
- Open when declaring AVX-512 integer data, or asking how its lanes are interpreted. [`__m512i`: 512-bit integer vector](m512i.md).
- Open when declaring AVX-512 single-precision data. [`__m512`: sixteen `f32` values](m512.md).
- Open when declaring AVX-512 double-precision data. [`__m512d`: eight `f64` values](m512d.md).
- Open when declaring vectors for bfloat16 dot products and conversions, or the 128-bit half-precision vector. [`__m128bh`, `__m256bh` and `__m512bh` for BF16, and `__m128h` for eight `f16` values](m128bh-m256bh-m512bh-and-m128h.md).
- Open when declaring 256-bit or 512-bit half-precision data. [`__m256h` and `__m512h`: 16 or 32 `f16` values](m256h-and-m512h.md).
- Open when an AVX-512 intrinsic takes a writemask or an enumerated control and its Rust type is needed. [`bf16`, the masks `__mmask8` to `__mmask64`, and the aliases `_MM_CMPINT_ENUM`, `_MM_MANTISSA_NORM_ENUM`, `_MM_MANTISSA_SIGN_ENUM` and `_MM_PERM_ENUM`](bf16-mmask8-to-mmask64-and-mm-enums.md).
- Open when reading what `__cpuid` or `__cpuid_count` returned. [`CpuidResult`: the `eax`, `ebx`, `ecx` and `edx` registers](cpuid-result.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
