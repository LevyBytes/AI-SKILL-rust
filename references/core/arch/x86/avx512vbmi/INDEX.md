# AVX-512 VBMI: byte permutes and bit-aligned byte selection

- Open when an index vector moves bytes of one vector across lanes, in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512 VBMI: `permutexvar_epi8`, any order of bytes](permutexvar-epi8.md).
- Open when an index vector picks bytes from two source vectors in 128-bit vectors, with or without a mask. [AVX-512 VBMI: `permutex2var_epi8`, bytes of two vectors by index, 128-bit vectors](permutex2var-epi8-128-bit.md).
- Open when an index vector picks bytes from two source vectors in 256-bit or 512-bit vectors, with or without a mask. [AVX-512 VBMI: `permutex2var_epi8`, bytes of two vectors by index, 256-bit and 512-bit vectors](permutex2var-epi8-256-bit-and-512-bit.md).
- Open when groups of eight bits that may start at any bit are taken out of 64-bit integers, in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512 VBMI: `multishift_epi64_epi8`, unaligned bytes of 64-bit elements](multishift-epi64-epi8.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
