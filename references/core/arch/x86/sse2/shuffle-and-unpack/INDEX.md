# SSE2 shuffles, interleaving and lane access

- Open when an immediate selects the new order of 32-bit lanes, or of the 16-bit lanes in one half. [SSE2: rearranging integer lanes with `_mm_shuffle_epi32`, `_mm_shufflehi_epi16` and `_mm_shufflelo_epi16`](shuffle-epi32-shufflehi-and-shufflelo-epi16.md).
- Open when each lane of a `__m128d` comes from a different vector. [SSE2: combining doubles of two vectors with `_mm_shuffle_pd` and `_mm_move_sd`](shuffle-pd-and-move-sd.md).
- Open when the upper or the lower `f64` lanes of two vectors are paired. [SSE2: interleaving doubles with `_mm_unpackhi_pd` and `_mm_unpacklo_pd`](unpackhi-pd-and-unpacklo-pd.md).
- Open when zipping the lower integers of two vectors, or widening them against zeros. [SSE2: interleaving low halves with `_mm_unpacklo_epi8`, `_mm_unpacklo_epi16`, `_mm_unpacklo_epi32` and `_mm_unpacklo_epi64`](unpacklo-epi8-to-epi64.md).
- Open when zipping the upper integers of two vectors, or widening them against zeros. [SSE2: interleaving high halves with `_mm_unpackhi_epi8`, `_mm_unpackhi_epi16`, `_mm_unpackhi_epi32` and `_mm_unpackhi_epi64`](unpackhi-epi8-to-epi64.md).
- Open when a single `i16` element is read from or replaced in a `__m128i`. [SSE2: one 16-bit lane with `_mm_extract_epi16` and `_mm_insert_epi16`](extract-epi16-and-insert-epi16.md).
- Open when the upper half of a `__m128i` must be cleared. [SSE2: keeping the low 64 bits with `_mm_move_epi64`](move-epi64.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
