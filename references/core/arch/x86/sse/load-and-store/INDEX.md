# SSE loads and stores

- Open when reading a `__m128` from aligned or unaligned memory, or in reverse order. [SSE: loading four floats with `_mm_load_ps`, `_mm_loadu_ps` and `_mm_loadr_ps`](load-ps-loadu-ps-and-loadr-ps.md).
- Open when a single `f32` in memory is duplicated across a `__m128`. [SSE: loading one float into every lane with `_mm_load1_ps` and `_mm_load_ps1`](load1-ps-and-load-ps1.md).
- Open when only one `f32` moves between memory and the first lane, with the other lanes zeroed on load. [SSE: loading and storing the lowest float with `_mm_load_ss` and `_mm_store_ss`](load-ss-and-store-ss.md).
- Open when writing a `__m128` to aligned or unaligned memory, or in reverse order. [SSE: storing four floats with `_mm_store_ps`, `_mm_storeu_ps` and `_mm_storer_ps`](store-ps-storeu-ps-and-storer-ps.md).
- Open when the first lane is repeated into four consecutive `f32` values of aligned memory. [SSE: storing the lowest float four times with `_mm_store1_ps` and `_mm_store_ps1`](store1-ps-and-store-ps1.md).
- Open when a store is flagged as unlikely to be used again soon, and `_mm_sfence` must follow before other accesses. [SSE: non-temporal store of four floats with `_mm_stream_ps`](stream-ps.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
