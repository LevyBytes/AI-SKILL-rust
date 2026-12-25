# SSE2 loads and stores

- Open when reading 128 bits of integers from aligned or unaligned memory. [SSE2: loading a `__m128i` with `_mm_load_si128` and `_mm_loadu_si128`](load-si128-and-loadu-si128.md).
- Open when only 16, 32 or 64 bits may be read, such as the tail of a buffer. [SSE2: partial integer loads `_mm_loadl_epi64`, `_mm_loadu_si16`, `_mm_loadu_si32` and `_mm_loadu_si64`](loadl-epi64-and-loadu-si16-to-si64.md).
- Open when reading a `__m128d` from aligned or unaligned memory, or in reverse order. [SSE2: loading two doubles with `_mm_load_pd`, `_mm_loadu_pd` and `_mm_loadr_pd`](load-pd-loadu-pd-and-loadr-pd.md).
- Open when a single `f64` in memory is duplicated across a `__m128d`. [SSE2: loading one double into both lanes with `_mm_load1_pd` and `_mm_load_pd1`](load1-pd-and-load-pd1.md).
- Open when a `__m128d` is filled one half at a time and the other lane must be cleared or kept. [SSE2: loading one double into the low or high lane with `_mm_load_sd`, `_mm_loadl_pd` and `_mm_loadh_pd`](load-sd-loadl-pd-and-loadh-pd.md).
- Open when writing 128 bits of integers to aligned or unaligned memory. [SSE2: storing a `__m128i` with `_mm_store_si128` and `_mm_storeu_si128`](store-si128-and-storeu-si128.md).
- Open when only the lowest 16, 32 or 64 bits of a vector are written. [SSE2: partial integer stores `_mm_storel_epi64`, `_mm_storeu_si16`, `_mm_storeu_si32` and `_mm_storeu_si64`](storel-epi64-and-storeu-si16-to-si64.md).
- Open when writing a `__m128d` to aligned or unaligned memory, or in reverse order. [SSE2: storing two doubles with `_mm_store_pd`, `_mm_storeu_pd` and `_mm_storer_pd`](store-pd-storeu-pd-and-storer-pd.md).
- Open when the first lane is repeated into two consecutive `f64` values of aligned memory. [SSE2: storing the low double twice with `_mm_store1_pd` and `_mm_store_pd1`](store1-pd-and-store-pd1.md).
- Open when only half of a `__m128d` is written to memory. [SSE2: storing one double from the low or high lane with `_mm_store_sd`, `_mm_storel_pd` and `_mm_storeh_pd`](store-sd-storel-pd-and-storeh-pd.md).
- Open when stored data is unlikely to be used again soon and `_mm_sfence` must follow before other accesses. [SSE2: non-temporal stores `_mm_stream_si128`, `_mm_stream_si32` and `_mm_stream_pd`](stream-si128-stream-si32-and-stream-pd.md).
- Open when only the bytes selected by the high bit of a mask are written to memory. [SSE2: masked non-temporal byte store with `_mm_maskmoveu_si128`](maskmoveu-si128.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
