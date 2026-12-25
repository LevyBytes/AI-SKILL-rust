# AVX-512F: storing vectors to memory

- Open when writing `i32` or `i64` lanes to memory aligned to the vector size, whole or under a mask. [AVX-512F: aligned stores of packed integers with `store_epi32` and `store_epi64`](store-epi32-and-epi64.md).
- Open when writing `i32` or `i64` lanes to memory that need not be aligned, whole or under a mask. [AVX-512F: unaligned stores of packed integers with `storeu_epi32` and `storeu_epi64`](storeu-epi32-and-epi64.md).
- Open when writing `f32` or `f64` lanes to memory aligned to the vector size, whole or under a mask. [AVX-512F: aligned stores of packed floats with `store_ps` and `store_pd`](store-ps-and-pd.md).
- Open when writing `f32` or `f64` lanes to memory that need not be aligned, whole or under a mask. [AVX-512F: unaligned stores of packed floats with `storeu_ps` and `storeu_pd`](storeu-ps-and-pd.md).
- Open when a whole `__m512i` is written to an aligned or an arbitrary address and no lane type or mask matters. [AVX-512F: storing 512 bits of integer data with `store_si512` and `storeu_si512`](store-si512-and-storeu-si512.md).
- Open when lane 0 is written to memory as a single `f32` or `f64` only if a mask bit is set. [AVX-512F: storing one float under a mask with `store_ss` and `store_sd`](store-ss-and-store-sd.md).
- Open when 64-byte aligned memory is written or read with a hint to minimize caching, or when checking where `_mm_sfence` must follow. [AVX-512F: non-temporal stores and loads with `stream_ps`, `stream_pd`, `stream_si512` and `stream_load_si512`](stream-stores-and-stream-load.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
