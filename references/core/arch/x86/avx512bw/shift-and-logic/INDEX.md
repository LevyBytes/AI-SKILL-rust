# AVX-512BW: shifts and bitwise reductions

- Open when all 16-bit elements move left with zeros shifted in by a count known at compile time, in 512-bit vectors, or in narrower ones under a mask. [AVX-512BW: `slli_epi16`, left shift by a constant](slli-epi16.md).
- Open when all 16-bit elements move left with zeros shifted in by one count held in a 128-bit vector, in 512-bit vectors, or in narrower ones under a mask. [AVX-512BW: `sll_epi16`, left shift by one run-time count](sll-epi16.md).
- Open when every 16-bit element moves left with zeros shifted in by its own count, in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512BW: `sllv_epi16`, left shift by a count per element](sllv-epi16.md).
- Open when all 16-bit elements move right with zeros shifted in by a count known at compile time, in 512-bit vectors, or in narrower ones under a mask. [AVX-512BW: `srli_epi16`, logical right shift by a constant](srli-epi16.md).
- Open when all 16-bit elements move right with zeros shifted in by one count held in a 128-bit vector, in 512-bit vectors, or in narrower ones under a mask. [AVX-512BW: `srl_epi16`, logical right shift by one run-time count](srl-epi16.md).
- Open when every 16-bit element moves right with zeros shifted in by its own count, in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512BW: `srlv_epi16`, logical right shift by a count per element](srlv-epi16.md).
- Open when all 16-bit elements move right with copies of the sign bit shifted in by a count known at compile time, in 512-bit vectors, or in narrower ones under a mask. [AVX-512BW: `srai_epi16`, arithmetic right shift by a constant](srai-epi16.md).
- Open when all 16-bit elements move right with copies of the sign bit shifted in by one count held in a 128-bit vector, in 512-bit vectors, or in narrower ones under a mask. [AVX-512BW: `sra_epi16`, arithmetic right shift by one run-time count](sra-epi16.md).
- Open when every 16-bit element moves right with copies of the sign bit shifted in by its own count, in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512BW: `srav_epi16`, arithmetic right shift by a count per element](srav-epi16.md).
- Open when each 128-bit lane of a 512-bit vector moves left or right by whole bytes with zeros shifted in. [AVX-512BW: `bslli_epi128` and `bsrli_epi128`, byte shifts of 128-bit lanes](bslli-epi128-and-bsrli-epi128.md).
- Open when one value must hold the bits set in every 8-bit or 16-bit element of a 128- or 256-bit vector, or of its masked elements. [AVX-512BW: `reduce_and_epi8` and `reduce_and_epi16`, bitwise AND of all elements](reduce-and-epi8-and-epi16.md).
- Open when one value must hold the bits set in any 8-bit or 16-bit element of a 128- or 256-bit vector, or of its masked elements. [AVX-512BW: `reduce_or_epi8` and `reduce_or_epi16`, bitwise OR of all elements](reduce-or-epi8-and-epi16.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
