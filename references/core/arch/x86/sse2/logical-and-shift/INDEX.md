# SSE2 bitwise logic and shifts

- Open when masking, merging or flipping bits of integer vectors. [SSE2: bitwise `_mm_and_si128`, `_mm_andnot_si128`, `_mm_or_si128` and `_mm_xor_si128`](and-andnot-or-and-xor-si128.md).
- Open when applying a comparison mask to a `__m128d`, or when clearing or flipping its sign bits. [SSE2: bitwise `_mm_and_pd`, `_mm_andnot_pd`, `_mm_or_pd` and `_mm_xor_pd`](and-andnot-or-and-xor-pd.md).
- Open when every lane moves left by the same compile-time number of bits. [SSE2: left shift by an immediate with `_mm_slli_epi16`, `_mm_slli_epi32` and `_mm_slli_epi64`](slli-epi16-to-epi64.md).
- Open when every lane moves left by one amount that is known only at run time. [SSE2: left shift by a register count with `_mm_sll_epi16`, `_mm_sll_epi32` and `_mm_sll_epi64`](sll-epi16-to-epi64.md).
- Open when unsigned lanes move right by a compile-time number of bits and zeros fill the top. [SSE2: logical right shift by an immediate with `_mm_srli_epi16`, `_mm_srli_epi32` and `_mm_srli_epi64`](srli-epi16-to-epi64.md).
- Open when unsigned lanes move right by one amount that is known only at run time. [SSE2: logical right shift by a register count with `_mm_srl_epi16`, `_mm_srl_epi32` and `_mm_srl_epi64`](srl-epi16-to-epi64.md).
- Open when signed lanes move right by a compile-time number of bits and keep their sign. [SSE2: arithmetic right shift by an immediate with `_mm_srai_epi16` and `_mm_srai_epi32`](srai-epi16-and-srai-epi32.md).
- Open when signed lanes move right by one run-time amount and keep their sign. [SSE2: arithmetic right shift by a register count with `_mm_sra_epi16` and `_mm_sra_epi32`](sra-epi16-and-sra-epi32.md).
- Open when all 128 bits slide left or right by whole bytes with zeros shifted in. [SSE2: shifting the whole register by bytes with `_mm_slli_si128`, `_mm_bslli_si128`, `_mm_srli_si128` and `_mm_bsrli_si128`](slli-si128-and-srli-si128-byte-shifts.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
