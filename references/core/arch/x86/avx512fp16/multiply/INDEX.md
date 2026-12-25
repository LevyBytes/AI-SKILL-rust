# AVX-512 FP16: multiplication, division, roots and reciprocals

- Open when packed `f16` values are multiplied in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512 FP16: `mul_ph`, multiplication of packed half-precision elements](mul-ph.md).
- Open when only the lowest `f16` values of two vectors are multiplied and the upper seven are copied from an operand. [AVX-512 FP16: `mul_sh`, scalar multiplication](mul-sh.md).
- Open when packed `f16` values are multiplied in a 512-bit vector with an explicit rounding mode, with or without a mask. [AVX-512 FP16: `mul_round_ph`, 512-bit multiplication with explicit rounding](mul-round-ph.md).
- Open when only the lowest `f16` values of two vectors are multiplied with an explicit rounding mode. [AVX-512 FP16: `mul_round_sh`, scalar multiplication with explicit rounding](mul-round-sh.md).
- Open when packed `f16` values are divided in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512 FP16: `div_ph`, division of packed half-precision elements](div-ph.md).
- Open when only the lowest `f16` values of two vectors are divided and the upper seven are copied from an operand. [AVX-512 FP16: `div_sh`, scalar division](div-sh.md).
- Open when packed `f16` values are divided in a 512-bit vector with an explicit rounding mode, with or without a mask. [AVX-512 FP16: `div_round_ph`, 512-bit division with explicit rounding](div-round-ph.md).
- Open when only the lowest `f16` values of two vectors are divided with an explicit rounding mode. [AVX-512 FP16: `div_round_sh`, scalar division with explicit rounding](div-round-sh.md).
- Open when the square root of every `f16` element is taken in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512 FP16: `sqrt_ph`, square root of packed half-precision elements](sqrt-ph.md).
- Open when only the lowest `f16` element is replaced by its square root and the upper seven are copied from an operand. [AVX-512 FP16: `sqrt_sh`, scalar square root](sqrt-sh.md).
- Open when the square root of every `f16` element is taken in a 512-bit vector with an explicit rounding mode, with or without a mask. [AVX-512 FP16: `sqrt_round_ph`, 512-bit square root with explicit rounding](sqrt-round-ph.md).
- Open when only the lowest `f16` element is replaced by its square root with an explicit rounding mode. [AVX-512 FP16: `sqrt_round_sh`, scalar square root with explicit rounding](sqrt-round-sh.md).
- Open when an approximation of `1 / x` is enough for packed `f16` elements, in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512 FP16: `rcp_ph`, approximate reciprocals](rcp-ph.md).
- Open when an approximation of `1 / x` is needed for the lowest `f16` element only. [AVX-512 FP16: `rcp_sh`, scalar approximate reciprocal](rcp-sh.md).
- Open when an approximation of `1 / sqrt(x)` is enough for packed `f16` elements, in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512 FP16: `rsqrt_ph`, approximate reciprocal square roots](rsqrt-ph.md).
- Open when an approximation of `1 / sqrt(x)` is needed for the lowest `f16` element only. [AVX-512 FP16: `rsqrt_sh`, scalar approximate reciprocal square root](rsqrt-sh.md).
- Open when every `f16` element of one vector is multiplied into a single value. [AVX-512 FP16: `reduce_mul_ph`, product of all half-precision elements](reduce-mul-ph.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
