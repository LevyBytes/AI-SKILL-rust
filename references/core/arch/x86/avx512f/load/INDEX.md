# AVX-512F: loading vectors from memory

- Open when reading `i32` lanes from memory aligned to the vector size, optionally keeping or zeroing lanes by mask. [AVX-512F: aligned loads of packed 32-bit integers with `load_epi32`](load-epi32.md).
- Open when reading `i64` lanes from memory aligned to the vector size, optionally keeping or zeroing lanes by mask. [AVX-512F: aligned loads of packed 64-bit integers with `load_epi64`](load-epi64.md).
- Open when reading `f32` lanes from memory aligned to the vector size, optionally keeping or zeroing lanes by mask. [AVX-512F: aligned loads of packed single-precision floats with `load_ps`](load-ps.md).
- Open when reading `f64` lanes from memory aligned to the vector size, optionally keeping or zeroing lanes by mask. [AVX-512F: aligned loads of packed double-precision floats with `load_pd`](load-pd.md).
- Open when reading `i32` lanes from memory that need not be aligned, optionally keeping or zeroing lanes by mask. [AVX-512F: unaligned loads of packed 32-bit integers with `loadu_epi32`](loadu-epi32.md).
- Open when reading `i64` lanes from memory that need not be aligned, optionally keeping or zeroing lanes by mask. [AVX-512F: unaligned loads of packed 64-bit integers with `loadu_epi64`](loadu-epi64.md).
- Open when reading `f32` lanes from memory that need not be aligned, optionally keeping or zeroing lanes by mask. [AVX-512F: unaligned loads of packed single-precision floats with `loadu_ps`](loadu-ps.md).
- Open when reading `f64` lanes from memory that need not be aligned, optionally keeping or zeroing lanes by mask. [AVX-512F: unaligned loads of packed double-precision floats with `loadu_pd`](loadu-pd.md).
- Open when a whole `__m512i` is read from an aligned or an arbitrary address and no lane type or mask matters. [AVX-512F: loading 512 bits of integer data with `load_si512` and `loadu_si512`](load-si512-and-loadu-si512.md).
- Open when a single `f32` or `f64` goes from memory to lane 0 only if a mask bit is set. [AVX-512F: loading one float under a mask with `load_ss` and `load_sd`](load-ss-and-load-sd.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
