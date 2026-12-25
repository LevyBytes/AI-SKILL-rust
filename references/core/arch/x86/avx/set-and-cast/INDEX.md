# AVX vector construction and casts

- Open when four `f64` or eight `f32` values are written out lane by lane, in either order. [AVX: vectors from given floats with `_mm256_set_pd`, `_mm256_set_ps`, `_mm256_setr_pd` and `_mm256_setr_ps`](set-and-setr-pd-and-ps.md).
- Open when a byte table or shuffle control is written out as constants in either order. [AVX: vectors from 32 bytes with `_mm256_set_epi8` and `_mm256_setr_epi8`](set-and-setr-epi8.md).
- Open when 16-bit constants are written out in either order. [AVX: vectors from sixteen `i16` values with `_mm256_set_epi16` and `_mm256_setr_epi16`](set-and-setr-epi16.md).
- Open when wide integer constants, such as permute indexes, are written out in either order. [AVX: vectors from `i32` or `i64` values with `_mm256_set_epi32`, `_mm256_set_epi64x`, `_mm256_setr_epi32` and `_mm256_setr_epi64x`](set-and-setr-epi32-and-epi64x.md).
- Open when every lane of a 256-bit vector receives the same value. [AVX: broadcasting a scalar with `_mm256_set1_pd`, `_mm256_set1_ps`, `_mm256_set1_epi8`, `_mm256_set1_epi16`, `_mm256_set1_epi32` and `_mm256_set1_epi64x`](set1-pd-ps-and-epi8-to-epi64x.md).
- Open when a high and a low half become one 256-bit vector. [AVX: joining two 128-bit vectors with `_mm256_set_m128`, `_mm256_set_m128d`, `_mm256_set_m128i`, `_mm256_setr_m128`, `_mm256_setr_m128d` and `_mm256_setr_m128i`](set-and-setr-m128-m128d-and-m128i.md).
- Open when a 256-bit accumulator or mask starts as zeros. [AVX: all-zero vectors with `_mm256_setzero_pd`, `_mm256_setzero_ps` and `_mm256_setzero_si256`](setzero-pd-ps-and-si256.md).
- Open when a placeholder vector is overwritten before use, or when asking how it differs from `MaybeUninit`. [AVX: vectors with indeterminate elements, `_mm256_undefined_pd`, `_mm256_undefined_ps` and `_mm256_undefined_si256`](undefined-pd-ps-and-si256.md).
- Open when the same 256 bits are used as another vector type without converting any value. [AVX: reinterpreting vectors with `_mm256_castpd_ps`, `_mm256_castpd_si256`, `_mm256_castps_pd`, `_mm256_castps_si256`, `_mm256_castsi256_pd` and `_mm256_castsi256_ps`](cast-between-pd-ps-and-si256.md).
- Open when a 256-bit result continues in 128-bit code. [AVX: taking the lower half with `_mm256_castps256_ps128`, `_mm256_castpd256_pd128` and `_mm256_castsi256_si128`](cast-to-ps128-pd128-and-si128.md).
- Open when a 128-bit vector is passed as 256 bits and the upper bits do not matter. [AVX: widening with an indeterminate upper half, `_mm256_castps128_ps256`, `_mm256_castpd128_pd256` and `_mm256_castsi128_si256`](cast-to-ps256-pd256-and-si256.md).
- Open when a 128-bit vector becomes 256 bits and the new bits must be zero. [AVX: widening with a zeroed upper half, `_mm256_zextps128_ps256`, `_mm256_zextpd128_pd256` and `_mm256_zextsi128_si256`](zext-to-ps256-pd256-and-si256.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
