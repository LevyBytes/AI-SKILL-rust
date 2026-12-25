# AVX-512 FP16: comparisons, minimum, maximum and class tests

- Open when packed `f16` elements are compared with a relation chosen by a constant, in 128-, 256- or 512-bit vectors, with or without an input mask. [AVX-512 FP16: `cmp_ph_mask`, packed comparison into a mask](cmp-ph-mask.md).
- Open when a 512-bit comparison of `f16` elements into a mask must suppress floating-point exceptions. [AVX-512 FP16: `cmp_round_ph_mask`, 512-bit comparison with exception control](cmp-round-ph-mask.md).
- Open when the lowest `f16` elements are compared with a relation chosen by a constant and the answer is a mask bit. [AVX-512 FP16: `cmp_sh_mask` and `cmp_round_sh_mask`, scalar comparison into a mask](cmp-sh-mask-and-cmp-round-sh-mask.md).
- Open when the lowest `f16` elements are compared with a relation chosen by a constant and the answer is 0 or 1. [AVX-512 FP16: `comi_sh` and `comi_round_sh`, scalar comparison into an integer](comi-sh-and-comi-round-sh.md).
- Open when a branch depends on one relation, such as less than, between the lowest `f16` elements of two vectors. [AVX-512 FP16: `comieq_sh`, `comineq_sh`, `comilt_sh`, `comile_sh`, `comigt_sh` and `comige_sh`](comieq-comineq-comilt-comile-comigt-comige-sh.md).
- Open when a branch depends on one relation between the lowest `f16` elements and quiet NaNs must not signal an exception. [AVX-512 FP16: `ucomieq_sh`, `ucomineq_sh`, `ucomilt_sh`, `ucomile_sh`, `ucomigt_sh` and `ucomige_sh`](ucomieq-ucomineq-ucomilt-ucomile-ucomigt-ucomige-sh.md).
- Open when the smaller of each pair of `f16` elements is kept in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512 FP16: `min_ph`, element-wise minimum of packed half-precision elements](min-ph.md).
- Open when the smaller of each pair of `f16` elements is kept in 512 bits with floating-point exceptions suppressed. [AVX-512 FP16: `min_round_ph`, 512-bit minimum with exception control](min-round-ph.md).
- Open when only the smaller of the two lowest `f16` elements is needed. [AVX-512 FP16: `min_sh` and `min_round_sh`, scalar minimum](min-sh-and-min-round-sh.md).
- Open when the larger of each pair of `f16` elements is kept in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512 FP16: `max_ph`, element-wise maximum of packed half-precision elements](max-ph.md).
- Open when the larger of each pair of `f16` elements is kept in 512 bits with floating-point exceptions suppressed. [AVX-512 FP16: `max_round_ph`, 512-bit maximum with exception control](max-round-ph.md).
- Open when only the larger of the two lowest `f16` elements is needed. [AVX-512 FP16: `max_sh` and `max_round_sh`, scalar maximum](max-sh-and-max-round-sh.md).
- Open when the smallest or largest `f16` value within one vector is needed. [AVX-512 FP16: `reduce_min_ph` and `reduce_max_ph`, extreme of all half-precision elements](reduce-min-ph-and-reduce-max-ph.md).
- Open when a mask must mark the `f16` elements that are NaN, infinite, zero, denormal or negative in 128-bit or 256-bit vectors. [AVX-512 FP16: `fpclass_ph_mask`, class test into a mask, 128-bit and 256-bit vectors](fpclass-ph-mask-128-bit-and-256-bit.md).
- Open when a mask must mark the `f16` elements that are NaN, infinite, zero, denormal or negative in 512-bit vectors. [AVX-512 FP16: `fpclass_ph_mask`, class test into a mask, 512-bit vectors](fpclass-ph-mask-512-bit.md).
- Open when only the lowest `f16` element is tested for NaN, infinity, zero, denormal or negative values. [AVX-512 FP16: `fpclass_sh_mask`, scalar class test](fpclass-sh-mask.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
