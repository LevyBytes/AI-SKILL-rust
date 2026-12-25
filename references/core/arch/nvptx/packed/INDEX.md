# NVPTX packed `f16x2` arithmetic

- Open when a signature takes or returns a pair of `f16` values and its size matters. [NVPTX packed half-precision type: `f16x2`](f16x2-type.md).
- Open when pairs of half-precision values are summed or their difference is needed. [NVPTX packed add and subtract: `f16x2_add` and `f16x2_sub`](f16x2-add-and-f16x2-sub.md).
- Open when products of half-precision pairs are needed, alone or added to a third pair with one rounding. [NVPTX packed multiply and fused multiply-add: `f16x2_mul` and `f16x2_fma`](f16x2-mul-and-f16x2-fma.md).
- Open when both half-precision values must change sign. [NVPTX packed negate: `f16x2_neg`](f16x2-neg-negate.md).
- Open when the smaller or larger half-precision value of each pair is kept and NaN may have to pass through. [NVPTX packed minimum and maximum: `f16x2_min`, `f16x2_max`, `f16x2_min_nan` and `f16x2_max_nan`](f16x2-min-and-f16x2-max.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
