# NEON intrinsics shared by Arm and AArch64

- Open when NEON registers are filled from memory: several registers in a row, one lane, one value for all lanes, or de-interleaved structures of two, three or four elements. [NEON: loads from memory](load/INDEX.md).
- Open when NEON registers are written to memory: several registers in a row, one lane, or interleaved structures of two, three or four elements. [NEON: stores to memory](store/INDEX.md).
- Open when NEON lanes are added, subtracted, averaged, negated or compared by distance, in normal, widening, narrowing, pairwise or saturating form. [NEON: addition, subtraction, negation and absolute difference](add-and-subtract/INDEX.md).
- Open when NEON lanes are multiplied, accumulated, reduced by dot product, or divided through an estimate. [NEON: multiplication, dot products and reciprocal estimates](multiply/INDEX.md).
- Open when NEON lanes are shifted, narrowed or widened by a shift, combined bit by bit, selected with a mask, or have their bits counted. [NEON: shifts, bitwise logic and bit counting](shift-and-logic/INDEX.md).
- Open when NEON code builds a lane mask by comparing vectors with each other or with zero, or by testing bits. [NEON: comparisons and bit tests](compare/INDEX.md).
- Open when NEON code needs the smaller or larger of two vectors or of adjacent lanes, or clamps a value. [NEON: minimum and maximum](minimum-and-maximum/INDEX.md).
- Open when NEON lanes change between integer and float, to another width, or to a whole number. [NEON: conversions, widening, narrowing and rounding](convert/INDEX.md).
- Open when the bits of a vector must be read as another lane type without conversion, and neither type is `f64`. [NEON: bit reinterpretation with `vreinterpret`](reinterpret/INDEX.md).
- Open when NEON lanes are rearranged, reversed, interleaved, copied to all lanes, or moved between vectors and scalars. [NEON: shuffles, broadcasts and lane access](shuffle/INDEX.md).
- Open when encryption, hashing or checksum code uses the hardware instructions through NEON types. [NEON: AES, SHA-1, SHA-256 and CRC32](cryptography/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
