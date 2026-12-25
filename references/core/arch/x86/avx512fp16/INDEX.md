# AVX-512 FP16: arithmetic, conversion and comparison of `f16` vectors

- Open when half-precision vectors are read from aligned or unaligned memory, or a single `f16` is loaded into the lowest element. [AVX-512 FP16: `load_ph`, `loadu_ph` and `load_sh`](load-ph-loadu-ph-and-load-sh.md).
- Open when half-precision vectors are written to aligned or unaligned memory, or only the lowest `f16` element is stored. [AVX-512 FP16: `store_ph`, `storeu_ph` and `store_sh`](store-ph-storeu-ph-and-store-sh.md).
- Open when `f16` elements are added, subtracted, summed across a vector or made absolute. [AVX-512 FP16: addition, subtraction and absolute value](add-and-subtract/INDEX.md).
- Open when real `f16` elements are multiplied or divided, or need a square root or an approximate reciprocal. [AVX-512 FP16: multiplication, division, roots and reciprocals](multiply/INDEX.md).
- Open when `f16` elements need `a * b` plus or minus `c`, negated or alternating. [AVX-512 FP16: fused multiply-add of real numbers](fused-multiply-add/INDEX.md).
- Open when vectors hold complex numbers as pairs of `f16` values and are multiplied, conjugated or accumulated. [AVX-512 FP16: complex numbers in half precision, `pch` and `sch`](complex-arithmetic/INDEX.md).
- Open when `f16` elements are compared, reduced to a minimum or maximum, or tested for NaN, infinity, zero or denormal values. [AVX-512 FP16: comparisons, minimum, maximum and class tests](compare/INDEX.md).
- Open when `f16` values are split into exponent and mantissa, rounded to a number of fraction bits, reduced to what rounding leaves, or scaled. [AVX-512 FP16: exponent, mantissa, rounding and scaling](float-parts-and-rounding/INDEX.md).
- Open when signed or unsigned 16-, 32- or 64-bit integers must become `f16` elements. [AVX-512 FP16: integers to half precision](convert-integers-to-ph/INDEX.md).
- Open when `f16` elements must become signed or unsigned 16-, 32- or 64-bit integers, rounded or truncated. [AVX-512 FP16: half precision to integers](convert-ph-to-integers/INDEX.md).
- Open when `f16` elements are widened to `f32` or `f64`, or `f32` or `f64` elements are narrowed to `f16`. [AVX-512 FP16: half precision to and from `f32` and `f64`](convert-between-ph-ps-and-pd/INDEX.md).
- Open when `f16` vectors are built from values, filled, blended or permuted, or their lowest element is read or replaced. [AVX-512 FP16: creating, filling and rearranging vectors](shuffle/INDEX.md).
- Open when a half-precision vector changes its type or width without changing the bits of its elements. [AVX-512 FP16: casts between vector types](reinterpret/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
