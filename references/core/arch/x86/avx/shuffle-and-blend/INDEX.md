# AVX shuffles, blends and lane access

- Open when an immediate picks lanes from `a` and `b` inside each 128-bit half. [AVX: shuffling two vectors with `_mm256_shuffle_pd` and `_mm256_shuffle_ps`](shuffle-pd-and-shuffle-ps.md).
- Open when the new order inside each 128-bit half is a compile-time constant. [AVX: rearranging one vector by an immediate with `_mm256_permute_pd` and `_mm256_permute_ps`, and the 128-bit forms](permute-pd-and-permute-ps.md).
- Open when the new lane order is known only at run time. [AVX: rearranging one vector by a control vector with `_mm256_permutevar_pd` and `_mm256_permutevar_ps`, and the 128-bit forms](permutevar-pd-and-permutevar-ps.md).
- Open when the halves of a vector are swapped, or halves of two vectors are combined. [AVX: selecting 128-bit halves of two vectors with `_mm256_permute2f128_pd`, `_mm256_permute2f128_ps` and `_mm256_permute2f128_si256`](permute2f128-pd-ps-and-si256.md).
- Open when the upper or lower half of a 256-bit vector is read or replaced. [AVX: one 128-bit half with `_mm256_insertf128_pd`, `_mm256_insertf128_ps`, `_mm256_insertf128_si256`, `_mm256_extractf128_pd`, `_mm256_extractf128_ps` and `_mm256_extractf128_si256`](insertf128-and-extractf128.md).
- Open when a single integer element is replaced in, or a 32-bit element read from, a `__m256i`. [AVX: one integer lane with `_mm256_insert_epi8`, `_mm256_insert_epi16`, `_mm256_insert_epi32` and `_mm256_extract_epi32`](insert-epi8-to-epi32-and-extract-epi32.md).
- Open when each lane is taken from one of two vectors, by a constant or by a comparison mask. [AVX: blending floats with `_mm256_blend_pd`, `_mm256_blend_ps`, `_mm256_blendv_pd` and `_mm256_blendv_ps`](blend-and-blendv-pd-and-ps.md).
- Open when zipping two vectors inside each 128-bit half. [AVX: interleaving floats with `_mm256_unpackhi_pd`, `_mm256_unpackhi_ps`, `_mm256_unpacklo_pd` and `_mm256_unpacklo_ps`](unpackhi-and-unpacklo-pd-and-ps.md).
- Open when every even or odd element must appear twice. [AVX: duplicating lanes with `_mm256_movedup_pd`, `_mm256_movehdup_ps` and `_mm256_moveldup_ps`](movedup-pd-movehdup-ps-and-moveldup-ps.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
