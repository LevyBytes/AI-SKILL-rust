# SSE float arithmetic

- Open when summing two `__m128` vectors in all four lanes or only in the lowest. [SSE: adding floats with `_mm_add_ps` and `_mm_add_ss`](add-ps-and-add-ss.md).
- Open when taking the difference of two `__m128` vectors in all four lanes or only in the lowest. [SSE: subtracting floats with `_mm_sub_ps` and `_mm_sub_ss`](sub-ps-and-sub-ss.md).
- Open when scaling or taking products of `__m128` vectors in all four lanes or only in the lowest. [SSE: multiplying floats with `_mm_mul_ps` and `_mm_mul_ss`](mul-ps-and-mul-ss.md).
- Open when computing quotients of `__m128` vectors in all four lanes or only in the lowest. [SSE: dividing floats with `_mm_div_ps` and `_mm_div_ss`](div-ps-and-div-ss.md).
- Open when a root of `f32` lanes is needed, packed or lowest lane only. [SSE: square roots with `_mm_sqrt_ps` and `_mm_sqrt_ss`](sqrt-ps-and-sqrt-ss.md).
- Open when an estimate of `1/x` or `1/sqrt(x)` is enough. [SSE: approximate reciprocals with `_mm_rcp_ps` and `_mm_rcp_ss`, and reciprocal square roots with `_mm_rsqrt_ps` and `_mm_rsqrt_ss`](rcp-and-rsqrt-ps-and-ss.md).
- Open when finding a maximum or enforcing a lower bound on `f32` lanes. [SSE: larger of two floats with `_mm_max_ps` and `_mm_max_ss`](max-ps-and-max-ss.md).
- Open when finding a minimum or enforcing an upper bound on `f32` lanes. [SSE: smaller of two floats with `_mm_min_ps` and `_mm_min_ss`](min-ps-and-min-ss.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
