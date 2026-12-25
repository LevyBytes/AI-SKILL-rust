# AVX2 shuffles, permutes, blends and broadcasts

- Open when bytes are reordered, looked up in 16-byte tables or zeroed, or when asking why each 128-bit half is shuffled separately. [AVX2: byte shuffle by a control vector with `_mm256_shuffle_epi8`](shuffle-epi8.md).
- Open when an immediate selects the new order of 32-bit lanes, or of 16-bit lanes in part of each half. [AVX2: rearranging inside 128-bit halves with `_mm256_shuffle_epi32`, `_mm256_shufflehi_epi16` and `_mm256_shufflelo_epi16`](shuffle-epi32-shufflehi-and-shufflelo-epi16.md).
- Open when a control vector may move any `i32` or `f32` lane to any position. [AVX2: any order of eight 32-bit lanes with `_mm256_permutevar8x32_epi32` and `_mm256_permutevar8x32_ps`](permutevar8x32-epi32-and-ps.md).
- Open when an immediate may move any `i64` or `f64` lane to any position. [AVX2: any order of four 64-bit lanes with `_mm256_permute4x64_epi64` and `_mm256_permute4x64_pd`](permute4x64-epi64-and-pd.md).
- Open when halves of integer vectors are swapped or combined. [AVX2: selecting 128-bit halves of two vectors with `_mm256_permute2x128_si256`](permute2x128-si256.md).
- Open when the upper or lower half of a `__m256i` is read or replaced. [AVX2: one 128-bit half with `_mm256_extracti128_si256` and `_mm256_inserti128_si256`](extracti128-and-inserti128-si256.md).
- Open when a single 8-bit or 16-bit element of a `__m256i` is needed as a scalar. [AVX2: reading one small lane with `_mm256_extract_epi8` and `_mm256_extract_epi16`](extract-epi8-and-extract-epi16.md).
- Open when 16-byte windows are cut from two joined vectors, separately in each 128-bit half. [AVX2: concatenate and shift by bytes with `_mm256_alignr_epi8`](alignr-epi8.md).
- Open when each lane is taken from one of two vectors, by a constant or by a mask vector. [AVX2: blending integers with `_mm256_blend_epi16`, `_mm256_blend_epi32`, `_mm_blend_epi32` and `_mm256_blendv_epi8`](blend-epi16-blend-epi32-and-blendv-epi8.md).
- Open when lane zero of an integer vector fills a whole vector. [AVX2: repeating the lowest integer with `_mm256_broadcastb_epi8`, `_mm256_broadcastw_epi16`, `_mm256_broadcastd_epi32` and `_mm256_broadcastq_epi64`, and the 128-bit forms](broadcastb-w-d-and-q-epi.md).
- Open when lane zero of a `__m128` or `__m128d` register fills a whole vector. [AVX2: repeating the lowest float with `_mm256_broadcastss_ps` and `_mm256_broadcastsd_pd`, and the 128-bit forms](broadcastss-ps-and-broadcastsd-pd.md).
- Open when the same 128 bits must be present in both halves of a `__m256i`. [AVX2: repeating 128 bits of integers with `_mm256_broadcastsi128_si256` and `_mm_broadcastsi128_si256`](broadcastsi128-si256.md).
- Open when zipping or widening the lower 8-bit lanes of each half, with a worked example. [AVX2: interleaving low bytes with `_mm256_unpacklo_epi8`](unpacklo-epi8.md).
- Open when zipping or widening the upper 8-bit lanes of each half, with a worked example. [AVX2: interleaving high bytes with `_mm256_unpackhi_epi8`](unpackhi-epi8.md).
- Open when words of two vectors are zipped inside each 128-bit half. [AVX2: interleaving 16-bit lanes with `_mm256_unpackhi_epi16` and `_mm256_unpacklo_epi16`](unpackhi-epi16-and-unpacklo-epi16.md).
- Open when doublewords of two vectors are zipped inside each 128-bit half. [AVX2: interleaving 32-bit lanes with `_mm256_unpackhi_epi32` and `_mm256_unpacklo_epi32`](unpackhi-epi32-and-unpacklo-epi32.md).
- Open when quadwords of two vectors are zipped inside each 128-bit half. [AVX2: interleaving 64-bit lanes with `_mm256_unpackhi_epi64` and `_mm256_unpacklo_epi64`](unpackhi-epi64-and-unpacklo-epi64.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
