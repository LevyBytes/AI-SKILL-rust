# SSE2 integer arithmetic

- Open when summing two `__m128i` vectors lane by lane without saturation. [SSE2: adding packed integers with `_mm_add_epi8`, `_mm_add_epi16`, `_mm_add_epi32` and `_mm_add_epi64`](add-epi8-to-epi64.md).
- Open when sums must clamp at the limits of the signed or unsigned 8-bit or 16-bit lane type. [SSE2: saturating addition with `_mm_adds_epi8`, `_mm_adds_epi16`, `_mm_adds_epu8` and `_mm_adds_epu16`](adds-saturating-epi-and-epu.md).
- Open when taking lane by lane differences of two `__m128i` vectors without saturation. [SSE2: subtracting packed integers with `_mm_sub_epi8`, `_mm_sub_epi16`, `_mm_sub_epi32` and `_mm_sub_epi64`](sub-epi8-to-epi64.md).
- Open when differences must clamp at the limits of the lane type, such as unsigned results that stop at zero. [SSE2: saturating subtraction with `_mm_subs_epi8`, `_mm_subs_epi16`, `_mm_subs_epu8` and `_mm_subs_epu16`](subs-saturating-epi-and-epu.md).
- Open when multiplying 16-bit lanes and keeping results of the same width. [SSE2: low half of 16-bit products with `_mm_mullo_epi16`](mullo-epi16.md).
- Open when fixed-point math needs the upper 16 bits of each 32-bit product, signed or unsigned. [SSE2: high half of 16-bit products with `_mm_mulhi_epi16` and `_mm_mulhi_epu16`](mulhi-epi16-and-mulhi-epu16.md).
- Open when unsigned 32-bit lanes must produce full 64-bit products. [SSE2: widening 32-bit multiplication with `_mm_mul_epu32`](mul-epu32.md).
- Open when computing dot products over signed 16-bit lanes with 32-bit sums. [SSE2: multiply and add adjacent pairs with `_mm_madd_epi16`](madd-epi16.md).
- Open when the distance between two blocks of bytes is summed in groups of eight. [SSE2: sums of absolute differences with `_mm_sad_epu8`](sad-epu8.md).
- Open when the mean of two vectors of 8-bit or 16-bit values is needed lane by lane. [SSE2: averages of unsigned integers with `_mm_avg_epu8` and `_mm_avg_epu16`](avg-epu8-and-avg-epu16.md).
- Open when finding a maximum or enforcing a lower bound on signed 16-bit or unsigned 8-bit lanes. [SSE2: larger of two integers with `_mm_max_epi16` and `_mm_max_epu8`](max-epi16-and-max-epu8.md).
- Open when finding a minimum or enforcing an upper bound on signed 16-bit or unsigned 8-bit lanes. [SSE2: smaller of two integers with `_mm_min_epi16` and `_mm_min_epu8`](min-epi16-and-min-epu8.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
