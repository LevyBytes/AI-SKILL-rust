# AVX-512 IFMA: 52-bit integer multiply-accumulate

- Open when two or four 52-bit multiplications run at once and the lower part of each 104-bit product is accumulated, with or without a mask. [AVX-512 IFMA: `madd52lo_epu64`, low half of 52-bit products, 128-bit and 256-bit vectors](madd52lo-epu64-128-bit-and-256-bit.md).
- Open when eight 52-bit multiplications run at once and the lower part of each 104-bit product is accumulated, with or without a mask. [AVX-512 IFMA: `madd52lo_epu64`, low half of 52-bit products, 512-bit vectors](madd52lo-epu64-512-bit.md).
- Open when two or four 52-bit multiplications run at once and the upper part of each 104-bit product is accumulated, with or without a mask. [AVX-512 IFMA: `madd52hi_epu64`, high half of 52-bit products, 128-bit and 256-bit vectors](madd52hi-epu64-128-bit-and-256-bit.md).
- Open when eight 52-bit multiplications run at once and the upper part of each 104-bit product is accumulated, with or without a mask. [AVX-512 IFMA: `madd52hi_epu64`, high half of 52-bit products, 512-bit vectors](madd52hi-epu64-512-bit.md).
- Open when 52-bit multiply-accumulate is compiled for `avxifma` in 128-bit or 256-bit vectors. [AVX-512 IFMA: `madd52lo_avx_epu64` and `madd52hi_avx_epu64`, for the `avxifma` target feature](madd52lo-avx-epu64-and-madd52hi-avx-epu64.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
