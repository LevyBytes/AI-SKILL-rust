# AVX2 integer arithmetic

- Open when summing two `__m256i` vectors lane by lane without saturation. [AVX2: adding packed integers with `_mm256_add_epi8`, `_mm256_add_epi16`, `_mm256_add_epi32` and `_mm256_add_epi64`](add-epi8-to-epi64.md).
- Open when sums must clamp at the limits of the signed or unsigned 8-bit or 16-bit lane type. [AVX2: saturating addition with `_mm256_adds_epi8`, `_mm256_adds_epi16`, `_mm256_adds_epu8` and `_mm256_adds_epu16`](adds-saturating-epi-and-epu.md).
- Open when taking lane by lane differences of two `__m256i` vectors without saturation. [AVX2: subtracting packed integers with `_mm256_sub_epi8`, `_mm256_sub_epi16`, `_mm256_sub_epi32` and `_mm256_sub_epi64`](sub-epi8-to-epi64.md).
- Open when differences must clamp at the limits of the lane type, such as unsigned results that stop at zero. [AVX2: saturating subtraction with `_mm256_subs_epi8`, `_mm256_subs_epi16`, `_mm256_subs_epu8` and `_mm256_subs_epu16`](subs-saturating-epi-and-epu.md).
- Open when adjacent integer lanes are added or subtracted, with or without saturation. [AVX2: horizontal integer arithmetic with `_mm256_hadd_epi16`, `_mm256_hadd_epi32`, `_mm256_hadds_epi16`, `_mm256_hsub_epi16`, `_mm256_hsub_epi32` and `_mm256_hsubs_epi16`](hadd-hadds-hsub-and-hsubs-epi.md).
- Open when multiplying integer lanes and keeping results of the same width. [AVX2: low half of products with `_mm256_mullo_epi16` and `_mm256_mullo_epi32`](mullo-epi16-and-mullo-epi32.md).
- Open when scaling 16-bit fixed-point values, signed, unsigned or rounded. [AVX2: high half of 16-bit products with `_mm256_mulhi_epi16`, `_mm256_mulhi_epu16` and the rounding `_mm256_mulhrs_epi16`](mulhi-epi16-mulhi-epu16-and-mulhrs-epi16.md).
- Open when signed or unsigned 32-bit lanes must produce full 64-bit products. [AVX2: widening 32-bit multiplication with `_mm256_mul_epi32` and `_mm256_mul_epu32`](mul-epi32-and-mul-epu32.md).
- Open when computing dot products over 16-bit or 8-bit lanes. [AVX2: multiply and add adjacent pairs with `_mm256_madd_epi16` and `_mm256_maddubs_epi16`](madd-epi16-and-maddubs-epi16.md).
- Open when the distance between blocks of bytes is summed in groups of eight or in quadruplets. [AVX2: sums of absolute differences with `_mm256_sad_epu8` and `_mm256_mpsadbw_epu8`](sad-epu8-and-mpsadbw-epu8.md).
- Open when the mean of two vectors of 8-bit or 16-bit values is needed lane by lane. [AVX2: averages of unsigned integers with `_mm256_avg_epu8` and `_mm256_avg_epu16`](avg-epu8-and-avg-epu16.md).
- Open when finding a maximum or enforcing a lower bound on 8, 16 or 32-bit lanes. [AVX2: larger of two integers with `_mm256_max_epi8`, `_mm256_max_epi16`, `_mm256_max_epi32`, `_mm256_max_epu8`, `_mm256_max_epu16` and `_mm256_max_epu32`](max-epi-and-max-epu.md).
- Open when finding a minimum or enforcing an upper bound on 8, 16 or 32-bit lanes. [AVX2: smaller of two integers with `_mm256_min_epi8`, `_mm256_min_epi16`, `_mm256_min_epi32`, `_mm256_min_epu8`, `_mm256_min_epu16` and `_mm256_min_epu32`](min-epi-and-min-epu.md).
- Open when the sign of packed integers must be dropped. [AVX2: absolute values with `_mm256_abs_epi8`, `_mm256_abs_epi16` and `_mm256_abs_epi32`](abs-epi8-to-epi32.md).
- Open when lanes are negated, kept or zeroed according to the sign of another vector. [AVX2: applying signs with `_mm256_sign_epi8`, `_mm256_sign_epi16` and `_mm256_sign_epi32`](sign-epi8-to-epi32.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
