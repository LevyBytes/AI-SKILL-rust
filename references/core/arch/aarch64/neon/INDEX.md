# NEON intrinsics only AArch64 has

- Open when AArch64 code loads one register with plain `vld1`, `f64` or 64-bit structures, a single lane, or a lane with acquire ordering. [AArch64 NEON: loads from memory](load/INDEX.md).
- Open when AArch64 code writes one register with plain `vst1`, `f64` or 64-bit structures, a single lane, or a lane with release ordering. [AArch64 NEON: stores to memory](store/INDEX.md).
- Open when AArch64 code adds, subtracts, negates or sums across lanes with `f64`, scalar, `_high` or saturating mixed-sign forms. [AArch64 NEON: addition, subtraction, reductions and absolute difference](add-and-subtract/INDEX.md).
- Open when AArch64 code multiplies complex numbers, doubles, scalars or upper halves, fuses by lane, divides, or takes square roots. [AArch64 NEON: multiplication, division and square root](multiply/INDEX.md).
- Open when AArch64 code shifts scalars, narrows into upper halves, inserts shifted bits, reverses bits, or selects doubles by mask. [AArch64 NEON: shifts, bit insertion and bit reversal](shift-and-logic/INDEX.md).
- Open when AArch64 code compares `f64` or 64-bit integer lanes, scalars, or any lanes with zero. [AArch64 NEON: comparisons and bit tests](compare/INDEX.md).
- Open when AArch64 code needs the extreme value of a whole vector, of pairs, of doubles or by magnitude. [AArch64 NEON: minimum and maximum](minimum-and-maximum/INDEX.md).
- Open when AArch64 code converts `f64` lanes or scalars, picks a rounding mode, narrows into the upper half, or rounds to whole numbers. [AArch64 NEON: conversions, narrowing and rounding](convert/INDEX.md).
- Open when the bits of `f64` or 64-bit polynomial lanes must be read as another lane type, or the reverse. [AArch64 NEON: bit reinterpretation with `f64` and `p64`](reinterpret/INDEX.md).
- Open when AArch64 code interleaves, separates or transposes vectors one result at a time, copies lanes between vectors, or moves `f64` lanes. [AArch64 NEON: shuffles, broadcasts and lane access](shuffle/INDEX.md).
- Open when bytes or halfwords of a vector index into a table held in registers. [AArch64 NEON: table lookups](table-lookup/INDEX.md).
- Open when hashing, the SM ciphers or a checksum use instructions that only AArch64 has. [AArch64 NEON: SHA-512, SHA-3, SM3, SM4 and CRC32 of 64 bits](cryptography/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
