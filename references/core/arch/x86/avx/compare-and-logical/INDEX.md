# AVX compares, tests and bitwise logic

- Open when a `_CMP_*` constant chooses the float comparison and the result is a lane mask. [AVX: compares by predicate with `_mm256_cmp_pd`, `_mm256_cmp_ps`, `_mm_cmp_pd`, `_mm_cmp_ps`, `_mm_cmp_sd` and `_mm_cmp_ss`](cmp-pd-ps-sd-and-ss.md).
- Open when a comparison result becomes bits that a branch can test. [AVX: sign bits as an integer mask with `_mm256_movemask_pd` and `_mm256_movemask_ps`](movemask-pd-and-movemask-ps.md).
- Open when applying a mask to a `__m256d`, or when clearing or flipping its sign bits. [AVX: bitwise `_mm256_and_pd`, `_mm256_andnot_pd`, `_mm256_or_pd` and `_mm256_xor_pd`](and-andnot-or-and-xor-pd.md).
- Open when applying a mask to a `__m256`, or when clearing or flipping its sign bits. [AVX: bitwise `_mm256_and_ps`, `_mm256_andnot_ps`, `_mm256_or_ps` and `_mm256_xor_ps`](and-andnot-or-and-xor-ps.md).
- Open when a branch depends on whether a `__m256i` is all zero under a mask, covers the mask, or neither. [AVX: testing integer bits with `_mm256_testz_si256`, `_mm256_testc_si256` and `_mm256_testnzc_si256`](testz-testc-and-testnzc-si256.md).
- Open when a branch depends on `ZF`, that is, on no lane having its sign bit set in both float vectors. [AVX: testing that no sign bits overlap with `_mm256_testz_pd` and `_mm256_testz_ps`, and the 128-bit forms](testz-pd-and-testz-ps.md).
- Open when a branch depends on `CF`, that is, on every sign bit of `b` also being set in `a`. [AVX: testing that sign bits are covered with `_mm256_testc_pd` and `_mm256_testc_ps`, and the 128-bit forms](testc-pd-and-testc-ps.md).
- Open when a branch depends on both `ZF` and `CF` being zero for two float vectors. [AVX: testing for mixed sign bits with `_mm256_testnzc_pd` and `_mm256_testnzc_ps`, and the 128-bit forms](testnzc-pd-and-testnzc-ps.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
