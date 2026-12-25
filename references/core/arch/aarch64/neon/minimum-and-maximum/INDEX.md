# AArch64 NEON: minimum and maximum

- Open when the larger of two doubles or `f16` scalars is wanted. [AArch64 NEON `vmax_f64`, `vmaxq_f64` and `vmaxh_f16`: maximum](vmax-f64-and-vmaxh-maximum.md).
- Open when the smaller of two doubles or `f16` scalars is wanted. [AArch64 NEON `vmin_f64`, `vminq_f64` and `vminh_f16`: minimum](vmin-f64-and-vminh-minimum.md).
- Open when the larger of two doubles or `f16` scalars is wanted through the maximum-number operation instead of `vmax`. [AArch64 NEON `vmaxnm_f64`, `vmaxnmq_f64` and `vmaxnmh_f16`: maximum number](vmaxnm-f64-and-vmaxnmh-maximum-number.md).
- Open when the smaller of two doubles or `f16` scalars is wanted through the minimum-number operation instead of `vmin`. [AArch64 NEON `vminnm_f64`, `vminnmq_f64` and `vminnmh_f16`: minimum number](vminnm-f64-and-vminnmh-minimum-number.md).
- Open when a whole vector of floats or signed integers is reduced to its largest lane. [AArch64 NEON `vmaxv` and `vmaxvq` for floats and signed integers: maximum across a vector](vmaxv-floats-signed.md).
- Open when a whole vector of `u8`, `u16` or `u32` is reduced to its largest lane. [AArch64 NEON `vmaxv` and `vmaxvq` for unsigned integers: maximum across a vector](vmaxv-unsigned.md).
- Open when a whole vector of floats or signed integers is reduced to its smallest lane. [AArch64 NEON `vminv` and `vminvq` for floats and signed integers: minimum across a vector](vminv-floats-signed.md).
- Open when a whole vector of `u8`, `u16` or `u32` is reduced to its smallest lane. [AArch64 NEON `vminv` and `vminvq` for unsigned integers: minimum across a vector](vminv-unsigned.md).
- Open when a float vector is reduced to its largest lane through the maximum-number operation. [AArch64 NEON `vmaxnmv` and `vmaxnmvq`: maximum number across a float vector](vmaxnmv-maximum-number-across-vector.md).
- Open when a float vector is reduced to its smallest lane through the minimum-number operation. [AArch64 NEON `vminnmv` and `vminnmvq`: minimum number across a float vector](vminnmv-minimum-number-across-vector.md).
- Open when adjacent pairs of Q registers, or the two lanes of a small float vector, are folded to the larger value. [AArch64 NEON `vpmaxq`, `vpmax_f16`, `vpmaxqd_f64` and `vpmaxs_f32`: maximum of neighbouring lanes](vpmax-pairwise-maximum.md).
- Open when adjacent pairs of Q registers, or the two lanes of a small float vector, are folded to the smaller value. [AArch64 NEON `vpminq`, `vpmin_f16`, `vpminqd_f64` and `vpmins_f32`: minimum of neighbouring lanes](vpmin-pairwise-minimum.md).
- Open when neighbouring floats are folded to the larger one through the maximum-number operation. [AArch64 NEON `vpmaxnm`, `vpmaxnmq`, `vpmaxnmqd_f64` and `vpmaxnms_f32`: maximum number of neighbouring lanes](vpmaxnm-pairwise-maximum-number.md).
- Open when neighbouring floats are folded to the smaller one through the minimum-number operation. [AArch64 NEON `vpminnm`, `vpminnmq`, `vpminnmqd_f64` and `vpminnms_f32`: minimum number of neighbouring lanes](vpminnm-pairwise-minimum-number.md).
- Open when the greater magnitude of two float lanes is wanted without separate `vabs` calls. [AArch64 NEON `vamax` and `vamaxq`: larger absolute value](vamax-absolute-maximum.md).
- Open when the lesser magnitude of two float lanes is wanted without separate `vabs` calls. [AArch64 NEON `vamin` and `vaminq`: smaller absolute value](vamin-absolute-minimum.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
