# SSE vector construction

- Open when four scalars become one vector and the argument order matters, or when only the lowest lane is given and the rest are zero. [SSE: building a `__m128` from given floats with `_mm_set_ps`, `_mm_setr_ps` and `_mm_set_ss`](set-ps-setr-ps-and-set-ss.md).
- Open when a constant or scalar `f32` value fills all lanes of a `__m128`. [SSE: broadcasting one float with `_mm_set1_ps` and `_mm_set_ps1`](set1-ps-and-set-ps1.md).
- Open when an accumulator starts at zero, or a comparison needs a vector of zeros. [SSE: an all-zero `__m128` with `_mm_setzero_ps`](setzero-ps.md).
- Open when a placeholder vector is overwritten before use, or when asking how it differs from `MaybeUninit`. [SSE: a `__m128` with indeterminate elements, `_mm_undefined_ps`](undefined-ps.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
