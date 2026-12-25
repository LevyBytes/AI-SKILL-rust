# AVX-512DQ: broadcasting, extracting and inserting blocks

- Open when the two lowest 32-bit integers of a 128-bit vector fill the whole result, in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512DQ: `broadcast_i32x2`, a pair of 32-bit integers repeated](broadcast-i32x2.md).
- Open when the two lowest `f32` elements of a 128-bit vector fill the whole result, in 256- or 512-bit vectors, with or without a mask. [AVX-512DQ: `broadcast_f32x2`, a pair of `f32` repeated](broadcast-f32x2.md).
- Open when a 128-bit block of two 64-bit integers fills every lane, in 256- or 512-bit vectors, with or without a mask. [AVX-512DQ: `broadcast_i64x2`, a pair of 64-bit integers repeated](broadcast-i64x2.md).
- Open when a 128-bit block of two `f64` elements fills every lane, in 256- or 512-bit vectors, with or without a mask. [AVX-512DQ: `broadcast_f64x2`, a pair of `f64` elements repeated](broadcast-f64x2.md).
- Open when eight `f32` elements or 32-bit integers fill both halves of a 512-bit vector. [AVX-512DQ: `broadcast_f32x8` and `broadcast_i32x8`, a 256-bit block repeated](broadcast-f32x8-and-broadcast-i32x8.md).
- Open when eight `f32` elements or 32-bit integers replace the lower or upper half of a 512-bit vector. [AVX-512DQ: `insertf32x8` and `inserti32x8`, replacing a 256-bit half](insertf32x8-and-inserti32x8.md).
- Open when two 64-bit integers are placed into one lane of a wider vector, in 256- or 512-bit vectors, with or without a mask. [AVX-512DQ: `inserti64x2`, replacing a 128-bit lane of 64-bit integers](inserti64x2.md).
- Open when two `f64` elements are placed into one lane of a wider vector, in 256- or 512-bit vectors, with or without a mask. [AVX-512DQ: `insertf64x2`, replacing a 128-bit lane of `f64`](insertf64x2.md).
- Open when the lower or upper eight 32-bit elements of a 512-bit vector are taken out. [AVX-512DQ: `extractf32x8_ps` and `extracti32x8_epi32`, one 256-bit half](extractf32x8-ps-and-extracti32x8-epi32.md).
- Open when two neighbouring 64-bit integers are taken out of a wider vector, in 256- or 512-bit vectors, with or without a mask. [AVX-512DQ: `extracti64x2_epi64`, one 128-bit lane of 64-bit integers](extracti64x2-epi64.md).
- Open when two neighbouring `f64` elements are taken out of a wider vector, in 256- or 512-bit vectors, with or without a mask. [AVX-512DQ: `extractf64x2_pd`, one 128-bit lane of `f64`](extractf64x2-pd.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
