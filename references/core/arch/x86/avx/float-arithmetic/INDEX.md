# AVX float arithmetic

- Open when summing two 256-bit float vectors lane by lane. [AVX: adding floats with `_mm256_add_pd` and `_mm256_add_ps`](add-pd-and-add-ps.md).
- Open when taking the difference of two 256-bit float vectors lane by lane. [AVX: subtracting floats with `_mm256_sub_pd` and `_mm256_sub_ps`](sub-pd-and-sub-ps.md).
- Open when scaling or taking products of 256-bit float vectors. [AVX: multiplying floats with `_mm256_mul_pd` and `_mm256_mul_ps`](mul-pd-and-mul-ps.md).
- Open when computing quotients of 256-bit float vectors. [AVX: dividing floats with `_mm256_div_pd` and `_mm256_div_ps`](div-pd-and-div-ps.md).
- Open when neighbouring lanes need opposite operations in one step, such as interleaved real and imaginary parts. [AVX: alternating add and subtract with `_mm256_addsub_pd` and `_mm256_addsub_ps`](addsub-pd-and-addsub-ps.md).
- Open when adjacent lanes are added or subtracted, or when checking how the pairs of `a` and `b` are ordered in the result. [AVX: horizontal float arithmetic with `_mm256_hadd_pd`, `_mm256_hadd_ps`, `_mm256_hsub_pd` and `_mm256_hsub_ps`](hadd-and-hsub-pd-and-ps.md).
- Open when an immediate chooses which `f32` products are summed and which lanes receive the sum. [AVX: dot product with `_mm256_dp_ps`](dp-ps.md).
- Open when finding a maximum or enforcing a lower bound on 256-bit float lanes. [AVX: larger of two floats with `_mm256_max_pd` and `_mm256_max_ps`](max-pd-and-max-ps.md).
- Open when finding a minimum or enforcing an upper bound on 256-bit float lanes. [AVX: smaller of two floats with `_mm256_min_pd` and `_mm256_min_ps`](min-pd-and-min-ps.md).
- Open when a root of every 256-bit float lane is needed. [AVX: square roots with `_mm256_sqrt_pd` and `_mm256_sqrt_ps`](sqrt-pd-and-sqrt-ps.md).
- Open when an estimate of `1/x` or `1/sqrt(x)` is enough, or its maximum relative error is needed. [AVX: approximate reciprocals `_mm256_rcp_ps` and `_mm256_rsqrt_ps`](rcp-ps-and-rsqrt-ps.md).
- Open when a `ROUNDING` constant selects nearest, down, up or truncation and the lanes stay floats. [AVX: rounding by mode with `_mm256_round_pd` and `_mm256_round_ps`](round-pd-and-round-ps.md).
- Open when float lanes go to the next higher or lower whole number. [AVX: rounding up or down with `_mm256_ceil_pd`, `_mm256_ceil_ps`, `_mm256_floor_pd` and `_mm256_floor_ps`](ceil-and-floor-pd-and-ps.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
