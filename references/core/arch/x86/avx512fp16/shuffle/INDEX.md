# AVX-512 FP16: creating, filling and rearranging vectors

- Open when a single `f16` value fills every element, or only the lowest with zeros above it. [AVX-512 FP16: `set1_ph` and `set_sh`, a vector from one value](set1-ph-and-set-sh.md).
- Open when eight, sixteen or thirty-two `f16` values are listed from the highest element to the lowest. [AVX-512 FP16: `set_ph`, a vector from separate values](set-ph.md).
- Open when eight, sixteen or thirty-two `f16` values are listed from the lowest element to the highest. [AVX-512 FP16: `setr_ph`, a vector from separate values in reverse order](setr-ph.md).
- Open when code needs a half-precision vector of zeros, or one whose contents do not matter yet. [AVX-512 FP16: `setzero_ph` and `undefined_ph`, a vector without input](setzero-ph-and-undefined-ph.md).
- Open when the lowest 16-bit element leaves a vector as an `f16` or `i16`, or an `i16` enters one. [AVX-512 FP16: `cvtsh_h`, `cvtsi128_si16` and `cvtsi16_si128`, the lowest element in and out](cvtsh-h-cvtsi128-si16-and-cvtsi16-si128.md).
- Open when the lowest `f16` element comes from one vector and the upper seven from another, with or without a mask. [AVX-512 FP16: `move_sh`, replacing the lowest element](move-sh.md).
- Open when a mask selects each `f16` element from one of two vectors. [AVX-512 FP16: `mask_blend_ph`, choosing between two vectors](blend-ph.md).
- Open when an index vector picks `f16` elements from one or two source vectors. [AVX-512 FP16: `permutexvar_ph` and `permutex2var_ph`, elements by index](permutexvar-ph-and-permutex2var-ph.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
