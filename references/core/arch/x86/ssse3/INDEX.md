# SSSE3 intrinsics

- Open when bytes are reordered, looked up in a 16-byte table, or zeroed by a flag in the control. [SSSE3: byte shuffle by a control vector with `_mm_shuffle_epi8`](shuffle-epi8.md).
- Open when a 16-byte window is cut from two joined `__m128i` vectors. [SSSE3: concatenate and shift by bytes with `_mm_alignr_epi8`](alignr-epi8.md).
- Open when the sign of packed integers must be dropped. [SSSE3: absolute values with `_mm_abs_epi8`, `_mm_abs_epi16` and `_mm_abs_epi32`](abs-epi8-to-epi32.md).
- Open when lanes are negated, kept or zeroed according to the sign of another vector. [SSSE3: applying signs with `_mm_sign_epi8`, `_mm_sign_epi16` and `_mm_sign_epi32`](sign-epi8-to-epi32.md).
- Open when adjacent integer lanes are added or subtracted, with or without saturation. [SSSE3: horizontal integer arithmetic with `_mm_hadd_epi16`, `_mm_hadd_epi32`, `_mm_hadds_epi16`, `_mm_hsub_epi16`, `_mm_hsub_epi32` and `_mm_hsubs_epi16`](hadd-hadds-hsub-and-hsubs-epi.md).
- Open when computing dot products of unsigned and signed bytes with 16-bit sums. [SSSE3: multiply unsigned by signed bytes and add pairs with `_mm_maddubs_epi16`](maddubs-epi16.md).
- Open when scaling signed 16-bit fixed-point values with rounding. [SSSE3: rounded high multiplication with `_mm_mulhrs_epi16`](mulhrs-epi16.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
