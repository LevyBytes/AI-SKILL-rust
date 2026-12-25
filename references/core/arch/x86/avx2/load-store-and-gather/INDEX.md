# AVX2 masked loads, stores and gathers

- Open when a lookup table of `i32` values is read at eight or four `i32` indexes at once. [AVX2: gathering 32-bit integers by 32-bit offsets with `_mm256_i32gather_epi32`, `_mm256_mask_i32gather_epi32` and the 128-bit forms](i32gather-epi32.md).
- Open when an `f32` table is read at eight or four `i32` indexes at once. [AVX2: gathering floats by 32-bit offsets with `_mm256_i32gather_ps`, `_mm256_mask_i32gather_ps` and the 128-bit forms](i32gather-ps.md).
- Open when `i64` values are read from a table at four or two `i32` indexes at once. [AVX2: gathering 64-bit integers by 32-bit offsets with `_mm256_i32gather_epi64`, `_mm256_mask_i32gather_epi64` and the 128-bit forms](i32gather-epi64.md).
- Open when an `f64` table is read at four or two `i32` indexes at once. [AVX2: gathering doubles by 32-bit offsets with `_mm256_i32gather_pd`, `_mm256_mask_i32gather_pd` and the 128-bit forms](i32gather-pd.md).
- Open when `i32` values are read from a table at four or two `i64` indexes at once. [AVX2: gathering 32-bit integers by 64-bit offsets with `_mm256_i64gather_epi32`, `_mm256_mask_i64gather_epi32` and the 128-bit forms](i64gather-epi32.md).
- Open when an `f32` table is read at four or two `i64` indexes at once. [AVX2: gathering floats by 64-bit offsets with `_mm256_i64gather_ps`, `_mm256_mask_i64gather_ps` and the 128-bit forms](i64gather-ps.md).
- Open when a table of `i64` values is read at four or two `i64` indexes at once. [AVX2: gathering 64-bit integers by 64-bit offsets with `_mm256_i64gather_epi64`, `_mm256_mask_i64gather_epi64` and the 128-bit forms](i64gather-epi64.md).
- Open when an `f64` table is read at four or two `i64` indexes at once. [AVX2: gathering doubles by 64-bit offsets with `_mm256_i64gather_pd`, `_mm256_mask_i64gather_pd` and the 128-bit forms](i64gather-pd.md).
- Open when only some integer lanes may be read and the others become zero. [AVX2: masked integer loads `_mm256_maskload_epi32` and `_mm256_maskload_epi64`, with 128-bit forms](maskload-epi32-and-maskload-epi64.md).
- Open when only the integer lanes selected by a mask are written to memory. [AVX2: masked integer stores `_mm256_maskstore_epi32` and `_mm256_maskstore_epi64`, with 128-bit forms](maskstore-epi32-and-maskstore-epi64.md).
- Open when aligned data is read that is unlikely to be used again soon. [AVX2: non-temporal load with `_mm256_stream_load_si256`](stream-load-si256.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
