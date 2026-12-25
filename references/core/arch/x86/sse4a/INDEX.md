# SSE4a intrinsics

- Open when reading a range of bits by index and length, given in a vector or as constants. [SSE4a: extracting a bit field with `_mm_extract_si64` and `_mm_extracti_si64`](extract-si64-and-extracti-si64.md).
- Open when replacing a range of bits by index and length, given in a vector or as constants. [SSE4a: inserting a bit field with `_mm_insert_si64` and `_mm_inserti_si64`](insert-si64-and-inserti-si64.md).
- Open when one `f64` or `f32` is written without polluting the caches and `_mm_sfence` must follow. [SSE4a: non-temporal scalar stores `_mm_stream_sd` and `_mm_stream_ss`](stream-sd-and-stream-ss.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
