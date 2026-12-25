# AVX-512 FP16: addition, subtraction and absolute value

- Open when packed `f16` values are added in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512 FP16: `add_ph`, addition of packed half-precision elements](add-ph.md).
- Open when only the lowest `f16` values of two vectors are added and the upper seven are copied from an operand. [AVX-512 FP16: `add_sh`, scalar addition](add-sh.md).
- Open when packed `f16` values are added in a 512-bit vector with an explicit rounding mode, with or without a mask. [AVX-512 FP16: `add_round_ph`, 512-bit addition with explicit rounding](add-round-ph.md).
- Open when only the lowest `f16` values of two vectors are added with an explicit rounding mode. [AVX-512 FP16: `add_round_sh`, scalar addition with explicit rounding](add-round-sh.md).
- Open when packed `f16` values are subtracted in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512 FP16: `sub_ph`, subtraction of packed half-precision elements](sub-ph.md).
- Open when only the lowest `f16` values of two vectors are subtracted and the upper seven are copied from an operand. [AVX-512 FP16: `sub_sh`, scalar subtraction](sub-sh.md).
- Open when packed `f16` values are subtracted in a 512-bit vector with an explicit rounding mode, with or without a mask. [AVX-512 FP16: `sub_round_ph`, 512-bit subtraction with explicit rounding](sub-round-ph.md).
- Open when only the lowest `f16` values of two vectors are subtracted with an explicit rounding mode. [AVX-512 FP16: `sub_round_sh`, scalar subtraction with explicit rounding](sub-round-sh.md).
- Open when the sign of every `f16` element is removed in 128-, 256- or 512-bit vectors. [AVX-512 FP16: `abs_ph`, absolute value of packed half-precision elements](abs-ph.md).
- Open when every `f16` element of one vector is added into a single value. [AVX-512 FP16: `reduce_add_ph`, sum of all half-precision elements](reduce-add-ph.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
