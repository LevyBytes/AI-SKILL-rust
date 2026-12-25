# AVX-512CD: repeated elements, leading zeros and masks as integers

- Open when code must learn which 32-bit elements repeat a lower element of the same vector, in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512CD: `conflict_epi32`, equal 32-bit elements within one vector](conflict-epi32.md).
- Open when code must learn which 64-bit elements repeat a lower element of the same vector, in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512CD: `conflict_epi64`, equal 64-bit elements within one vector](conflict-epi64.md).
- Open when code counts the zero bits above the highest set bit of every 32-bit integer in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512CD: `lzcnt_epi32`, leading zero bits per 32-bit element](lzcnt-epi32.md).
- Open when code counts the zero bits above the highest set bit of every 64-bit integer in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512CD: `lzcnt_epi64`, leading zero bits per 64-bit element](lzcnt-epi64.md).
- Open when the value of an 8-bit mask fills 64-bit elements, or that of a 16-bit mask fills 32-bit elements. [AVX-512CD: `broadcastmb_epi64` and `broadcastmw_epi32`, a mask as an integer in every element](broadcastmb-epi64-and-broadcastmw-epi32.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
