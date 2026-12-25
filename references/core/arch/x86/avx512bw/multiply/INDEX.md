# AVX-512BW: multiplication and sums of products

- Open when 16-bit elements are multiplied and only the low 16 bits of each product are kept, in 512-bit vectors, or in narrower ones under a mask. [AVX-512BW: `mullo_epi16`, low half of 16-bit products](mullo-epi16.md).
- Open when signed 16-bit elements are multiplied and only the upper 16 bits of each 32-bit product are kept, in 512-bit vectors, or in narrower ones under a mask. [AVX-512BW: `mulhi_epi16`, high half of signed 16-bit products](mulhi-epi16.md).
- Open when unsigned 16-bit elements are multiplied and only the upper 16 bits of each 32-bit product are kept, in 512-bit vectors, or in narrower ones under a mask. [AVX-512BW: `mulhi_epu16`, high half of unsigned 16-bit products](mulhi-epu16.md).
- Open when signed 16-bit elements are multiplied and the upper part of each product is kept with rounding, in 512-bit vectors, or in narrower ones under a mask. [AVX-512BW: `mulhrs_epi16`, rounded high half of signed products](mulhrs-epi16.md).
- Open when signed 16-bit pairs are multiplied and neighbouring products are added into 32-bit integers, in 512-bit vectors, or in narrower ones under a mask. [AVX-512BW: `madd_epi16`, sums of two 16-bit products](madd-epi16.md).
- Open when unsigned bytes are multiplied with signed bytes and neighbouring products are added with saturation into 16-bit integers, in 512-bit vectors, or in narrower ones under a mask. [AVX-512BW: `maddubs_epi16`, sums of two byte products](maddubs-epi16.md).
- Open when all 8-bit or 16-bit elements of a 128- or 256-bit vector, or only those a mask selects, are multiplied into one value. [AVX-512BW: `reduce_mul_epi8` and `reduce_mul_epi16`, product of all elements](reduce-mul-epi8-and-epi16.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
