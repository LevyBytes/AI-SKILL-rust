# AVX-512DQ: 64-bit integer products, conversions, float logic and 8-bit masks

- Open when 64-bit integers are multiplied and the low 64 bits of each product are kept in 128-bit or 256-bit vectors, with or without a mask. [AVX-512DQ: `mullo_epi64`, low half of 64-bit products, 128-bit and 256-bit vectors](mullo-epi64-128-bit-and-256-bit.md).
- Open when 64-bit integers are multiplied and the low 64 bits of each product are kept in 512-bit vectors, with or without a mask. [AVX-512DQ: `mullo_epi64`, low half of 64-bit products, 512-bit vectors](mullo-epi64-512-bit.md).
- Open when signed or unsigned 64-bit integers are converted to `f64` or `f32` vectors, or back with rounding or truncation. [AVX-512DQ: conversions between 64-bit integers and floating point](convert/INDEX.md).
- Open when `f32` or `f64` vectors are combined bit by bit with AND, ANDNOT, OR or XOR. [AVX-512DQ: bitwise logic on floating-point vectors](shift-and-logic/INDEX.md).
- Open when floating-point code picks a minimum or maximum with sign control, or tests elements for NaN, infinity, zero, denormal or negative values. [AVX-512DQ: range selection and floating-point class tests](compare/INDEX.md).
- Open when range reduction needs what is left of a floating-point value after rounding it to a number of fraction bits. [AVX-512DQ: reduced arguments with the `reduce` intrinsics](reduced-argument/INDEX.md).
- Open when blocks of two or eight elements are repeated across a vector, taken out of it or put into it. [AVX-512DQ: broadcasting, extracting and inserting blocks](shuffle/INDEX.md).
- Open when 8-bit mask values are combined, tested, shifted, loaded, stored, or converted from and to integers and vectors, or 16-bit masks are added or tested. [AVX-512DQ: operations on `__mmask8`, and `__mmask16` addition and tests](mask-registers/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
