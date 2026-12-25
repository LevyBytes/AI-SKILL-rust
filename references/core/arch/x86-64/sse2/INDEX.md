# SSE2 intrinsics with 64-bit integers

- Open when the lower double becomes a 64-bit integer, with or without truncation, or is set from one. [SSE2: `f64` and `i64` with `_mm_cvtsd_si64`, `_mm_cvttsd_si64`, `_mm_cvtsi64_sd` and their `x` aliases](cvtsd-si64-cvttsd-si64-and-cvtsi64-sd.md).
- Open when a general-purpose register value enters or leaves the low half of a `__m128i` unchanged. [SSE2: moving an `i64` with `_mm_cvtsi64_si128`, `_mm_cvtsi128_si64` and their `x` forms](cvtsi64-si128-and-cvtsi128-si64.md).
- Open when a single aligned 64-bit value is unlikely to be used again soon and `_mm_sfence` must follow. [SSE2: non-temporal store of one `i64` with `_mm_stream_si64`](stream-si64.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
