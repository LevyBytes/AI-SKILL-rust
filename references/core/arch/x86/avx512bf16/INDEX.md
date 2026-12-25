# AVX-512 BF16: conversions to BF16 and dot products

- Open when one `f32` vector, or a single `f32`, is narrowed to BF16. [AVX-512 BF16: `cvtneps_pbh` and `cvtness_sbh`, `f32` to BF16](cvtneps-pbh-and-cvtness-sbh.md).
- Open when two `f32` vectors are narrowed into a single BF16 vector of the same width, in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512 BF16: `cvtne2ps_pbh`, two `f32` vectors to one BF16 vector](cvtne2ps-pbh.md).
- Open when BF16 elements, or a single BF16 value, are widened to `f32`. [AVX-512 BF16: `cvtpbh_ps` and `cvtsbh_ss`, BF16 to `f32`](cvtpbh-ps-and-cvtsbh-ss.md).
- Open when pairs of BF16 elements are multiplied and accumulated into `f32` elements in 128-bit or 256-bit vectors, with or without a mask. [AVX-512 BF16: `dpbf16_ps`, dot products of BF16 pairs, 128-bit and 256-bit vectors](dpbf16-ps-128-bit-and-256-bit.md).
- Open when pairs of BF16 elements are multiplied and accumulated into `f32` elements in 512-bit vectors, with or without a mask. [AVX-512 BF16: `dpbf16_ps`, dot products of BF16 pairs, 512-bit vectors](dpbf16-ps-512-bit.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
