# AVX2 bitwise logic and shifts

- Open when masking, merging or flipping bits of 256-bit integer vectors. [AVX2: bitwise `_mm256_and_si256`, `_mm256_andnot_si256`, `_mm256_or_si256` and `_mm256_xor_si256`](and-andnot-or-and-xor-si256.md).
- Open when every lane moves left by the same compile-time number of bits. [AVX2: left shift by an immediate with `_mm256_slli_epi16`, `_mm256_slli_epi32` and `_mm256_slli_epi64`](slli-epi16-to-epi64.md).
- Open when every lane moves left by one amount that is known only at run time. [AVX2: left shift by a register count with `_mm256_sll_epi16`, `_mm256_sll_epi32` and `_mm256_sll_epi64`](sll-epi16-to-epi64.md).
- Open when each lane moves left by its own amount from a second vector. [AVX2: left shift by per-lane counts with `_mm256_sllv_epi32` and `_mm256_sllv_epi64`, and the 128-bit forms](sllv-epi32-and-sllv-epi64.md).
- Open when unsigned lanes move right by a compile-time number of bits and zeros fill the top. [AVX2: logical right shift by an immediate with `_mm256_srli_epi16`, `_mm256_srli_epi32` and `_mm256_srli_epi64`](srli-epi16-to-epi64.md).
- Open when unsigned lanes move right by one amount that is known only at run time. [AVX2: logical right shift by a register count with `_mm256_srl_epi16`, `_mm256_srl_epi32` and `_mm256_srl_epi64`](srl-epi16-to-epi64.md).
- Open when each unsigned lane moves right by its own amount from a second vector. [AVX2: logical right shift by per-lane counts with `_mm256_srlv_epi32` and `_mm256_srlv_epi64`, and the 128-bit forms](srlv-epi32-and-srlv-epi64.md).
- Open when signed lanes move right by a compile-time number of bits and keep their sign. [AVX2: arithmetic right shift by an immediate with `_mm256_srai_epi16` and `_mm256_srai_epi32`](srai-epi16-and-srai-epi32.md).
- Open when signed lanes move right by one run-time amount and keep their sign. [AVX2: arithmetic right shift by a register count with `_mm256_sra_epi16` and `_mm256_sra_epi32`](sra-epi16-and-sra-epi32.md).
- Open when each signed lane moves right by its own amount and keeps its sign. [AVX2: arithmetic right shift by per-lane counts with `_mm256_srav_epi32` and `_mm_srav_epi32`](srav-epi32.md).
- Open when each half of a vector slides by whole bytes and nothing crosses the middle. [AVX2: shifting 128-bit halves by bytes with `_mm256_slli_si256`, `_mm256_bslli_epi128`, `_mm256_srli_si256` and `_mm256_bsrli_epi128`](slli-si256-and-srli-si256-byte-shifts.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
