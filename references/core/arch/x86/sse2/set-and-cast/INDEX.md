# SSE2 vector construction and casts

- Open when a `__m128i` is written out as constants and the last argument is lane zero. [SSE2: integers from highest to lowest lane with `_mm_set_epi8`, `_mm_set_epi16`, `_mm_set_epi32` and `_mm_set_epi64x`](set-epi8-to-epi64x.md).
- Open when a `__m128i` is written out as constants and the first argument is lane zero. [SSE2: integers in memory order with `_mm_setr_epi8`, `_mm_setr_epi16` and `_mm_setr_epi32`](setr-epi8-to-epi32.md).
- Open when every lane of a `__m128i` receives the same scalar. [SSE2: broadcasting one integer with `_mm_set1_epi8`, `_mm_set1_epi16`, `_mm_set1_epi32` and `_mm_set1_epi64x`](set1-epi8-to-epi64x.md).
- Open when two `f64` values become one vector in either order, or only the lower lane is given. [SSE2: building a `__m128d` with `_mm_set_pd`, `_mm_setr_pd` and `_mm_set_sd`](set-pd-setr-pd-and-set-sd.md).
- Open when a scalar `f64` value fills both lanes of a `__m128d`. [SSE2: broadcasting one double with `_mm_set1_pd` and `_mm_set_pd1`](set1-pd-and-set-pd1.md).
- Open when an accumulator, a mask or a widening partner starts as zeros. [SSE2: all-zero vectors with `_mm_setzero_pd` and `_mm_setzero_si128`](setzero-pd-and-setzero-si128.md).
- Open when a placeholder vector is overwritten before use, or when asking how it differs from `MaybeUninit`. [SSE2: vectors with indeterminate elements, `_mm_undefined_pd` and `_mm_undefined_si128`](undefined-pd-and-undefined-si128.md).
- Open when the same 128 bits are used as another vector type without converting any value. [SSE2: reinterpreting vectors with `_mm_castpd_ps`, `_mm_castpd_si128`, `_mm_castps_pd`, `_mm_castps_si128`, `_mm_castsi128_pd` and `_mm_castsi128_ps`](cast-between-ps-pd-and-si128.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
