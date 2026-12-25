# AVX loads and stores

- Open when reading 256 bits from memory that is known to be 32-byte aligned. [AVX: aligned loads `_mm256_load_pd`, `_mm256_load_ps` and `_mm256_load_si256`](load-pd-ps-and-si256.md).
- Open when reading 256 bits from a slice with no alignment guarantee, possibly across a cache line. [AVX: unaligned loads `_mm256_loadu_pd`, `_mm256_loadu_ps`, `_mm256_loadu_si256` and `_mm256_lddqu_si256`](loadu-pd-ps-si256-and-lddqu-si256.md).
- Open when writing 256 bits to memory that is known to be 32-byte aligned. [AVX: aligned stores `_mm256_store_pd`, `_mm256_store_ps` and `_mm256_store_si256`](store-pd-ps-and-si256.md).
- Open when writing 256 bits to a slice with no alignment guarantee. [AVX: unaligned stores `_mm256_storeu_pd`, `_mm256_storeu_ps` and `_mm256_storeu_si256`](storeu-pd-ps-and-si256.md).
- Open when only some lanes may be read and the others become zero, such as the end of an array. [AVX: masked float loads `_mm256_maskload_pd` and `_mm256_maskload_ps`, with 128-bit forms](maskload-pd-and-maskload-ps.md).
- Open when only the lanes selected by a mask are written to memory. [AVX: masked float stores `_mm256_maskstore_pd` and `_mm256_maskstore_ps`, with 128-bit forms](maskstore-pd-and-maskstore-ps.md).
- Open when one float or one 128-bit vector in memory is repeated across a 256-bit vector. [AVX: broadcasts from memory `_mm256_broadcast_ss`, `_mm256_broadcast_sd`, `_mm256_broadcast_ps` and `_mm256_broadcast_pd`](broadcast-ss-sd-ps-and-pd.md).
- Open when the upper and lower half of one vector come from different addresses. [AVX: loading two 128-bit halves with `_mm256_loadu2_m128`, `_mm256_loadu2_m128d` and `_mm256_loadu2_m128i`](loadu2-m128-m128d-and-m128i.md).
- Open when the upper and lower half of one vector go to different addresses. [AVX: storing two 128-bit halves with `_mm256_storeu2_m128`, `_mm256_storeu2_m128d` and `_mm256_storeu2_m128i`](storeu2-m128-m128d-and-m128i.md).
- Open when stored data is unlikely to be used again soon, the address is aligned and `_mm_sfence` must follow. [AVX: non-temporal stores `_mm256_stream_pd`, `_mm256_stream_ps` and `_mm256_stream_si256`](stream-pd-ps-and-si256.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
