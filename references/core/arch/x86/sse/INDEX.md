# SSE intrinsics

- Open when `f32` values move between memory and a `__m128`, aligned, unaligned, reversed, repeated or non-temporal. [SSE loads and stores](load-and-store/INDEX.md).
- Open when a `__m128` is built from `f32` values, from zeros, or left with indeterminate contents. [SSE vector construction](set/INDEX.md).
- Open when adding, subtracting, multiplying, dividing, taking roots or reciprocals, or finding the larger or smaller of `f32` lanes. [SSE float arithmetic](float-arithmetic/INDEX.md).
- Open when comparing `f32` lanes, turning the result into an integer or bit mask, or combining lane masks. [SSE compares and bitwise logic](compare-and-logical/INDEX.md).
- Open when the lowest `f32` of a `__m128` becomes an integer or a scalar, or an `i32` becomes its lowest lane. [SSE conversions between `f32` and `i32`](convert/INDEX.md).
- Open when `f32` lanes change position, or lanes of two `__m128` vectors are combined. [SSE shuffles, interleaving and moves](shuffle-and-unpack/INDEX.md).
- Open when code reads or changes floating-point exception flags, exception masks, the rounding mode or flush-to-zero. [SSE MXCSR control and status register](mxcsr/INDEX.md).
- Open when data should be fetched into a cache level before it is used, or when judging whether manual prefetching helps. [SSE: `_mm_prefetch` and its strategies `_MM_HINT_T0`, `_MM_HINT_T1`, `_MM_HINT_T2`, `_MM_HINT_NTA`, `_MM_HINT_ET0` and `_MM_HINT_ET1`](mm-prefetch-and-mm-hint.md).
- Open when code uses any `_mm_stream_*` store and needs the fence that prevents data races under the Rust memory model. [SSE: `_mm_sfence` and the safety of non-temporal stores](mm-sfence.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
