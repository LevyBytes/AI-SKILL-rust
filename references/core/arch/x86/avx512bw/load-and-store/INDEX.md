# AVX-512BW: loads and stores of 8-bit and 16-bit elements

- Open when 8-bit elements are read from memory of any alignment, whole or with masked elements left out. [AVX-512BW: `loadu_epi8`, unaligned loads of 8-bit integers](loadu-epi8.md).
- Open when 16-bit elements are read from memory of any alignment, whole or with masked elements left out. [AVX-512BW: `loadu_epi16`, unaligned loads of 16-bit integers](loadu-epi16.md).
- Open when 8-bit or 16-bit elements are written to memory of any alignment, whole or only where a mask is set. [AVX-512BW: `storeu_epi8` and `storeu_epi16`, unaligned stores](storeu-epi8-and-storeu-epi16.md).
- Open when 16-bit elements selected by a mask are cut to bytes and written straight to memory. [AVX-512BW: `cvtepi16_storeu_epi8`, truncating masked store](cvtepi16-storeu-epi8.md).
- Open when 16-bit elements selected by a mask are clamped to signed or unsigned bytes and written straight to memory. [AVX-512BW: `cvtsepi16_storeu_epi8` and `cvtusepi16_storeu_epi8`, saturating masked stores](cvtsepi16-and-cvtusepi16-storeu-epi8.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
