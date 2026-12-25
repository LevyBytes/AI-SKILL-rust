# AVX2 compares and integer width conversions

- Open when searching for a byte or value, or marking matching lanes of two `__m256i` vectors. [AVX2: integer equality with `_mm256_cmpeq_epi8`, `_mm256_cmpeq_epi16`, `_mm256_cmpeq_epi32` and `_mm256_cmpeq_epi64`](cmpeq-epi8-to-epi64.md).
- Open when marking lanes of `a` that exceed those of `b`. [AVX2: integer greater-than with `_mm256_cmpgt_epi8`, `_mm256_cmpgt_epi16`, `_mm256_cmpgt_epi32` and `_mm256_cmpgt_epi64`](cmpgt-epi8-to-epi64.md).
- Open when a comparison of 32 bytes becomes bits that a branch or `trailing_zeros` can use. [AVX2: byte sign bits as an integer mask with `_mm256_movemask_epi8`](movemask-epi8.md).
- Open when signed lanes of a 128-bit vector are widened to fill 256 bits. [AVX2: sign-extending integers with `_mm256_cvtepi8_epi16`, `_mm256_cvtepi8_epi32`, `_mm256_cvtepi8_epi64`, `_mm256_cvtepi16_epi32`, `_mm256_cvtepi16_epi64` and `_mm256_cvtepi32_epi64`](cvtepi8-to-cvtepi32-sign-extend.md).
- Open when unsigned lanes of a 128-bit vector are widened to fill 256 bits. [AVX2: zero-extending integers with `_mm256_cvtepu8_epi16`, `_mm256_cvtepu8_epi32`, `_mm256_cvtepu8_epi64`, `_mm256_cvtepu16_epi32`, `_mm256_cvtepu16_epi64` and `_mm256_cvtepu32_epi64`](cvtepu8-to-cvtepu32-zero-extend.md).
- Open when two vectors of wide integers become one vector of half as wide lanes. [AVX2: narrowing with saturation, `_mm256_packs_epi16`, `_mm256_packs_epi32`, `_mm256_packus_epi16` and `_mm256_packus_epi32`](packs-and-packus-epi16-and-epi32.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
