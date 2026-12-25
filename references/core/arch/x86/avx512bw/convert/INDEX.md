# AVX-512BW: 8-bit and 16-bit integer conversions

- Open when signed bytes are widened to 16-bit integers in 512-bit vectors, or in narrower ones under a mask. [AVX-512BW: `cvtepi8_epi16`, sign extension of bytes](cvtepi8-epi16.md).
- Open when unsigned bytes are widened to 16-bit integers in 512-bit vectors, or in narrower ones under a mask. [AVX-512BW: `cvtepu8_epi16`, zero extension of bytes](cvtepu8-epi16.md).
- Open when 16-bit elements are narrowed to bytes by dropping their upper half, in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512BW: `cvtepi16_epi8`, 16-bit to 8-bit integers with truncation](cvtepi16-epi8.md).
- Open when signed 16-bit elements are narrowed to bytes and values out of range must clamp, in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512BW: `cvtsepi16_epi8`, 16-bit to 8-bit integers with signed saturation](cvtsepi16-epi8.md).
- Open when unsigned 16-bit elements are narrowed to unsigned bytes and values out of range must clamp, in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512BW: `cvtusepi16_epi8`, 16-bit to 8-bit integers with unsigned saturation](cvtusepi16-epi8.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
