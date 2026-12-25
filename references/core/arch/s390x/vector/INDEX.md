# s390x vector facility intrinsics

- Open when moving vectors to and from memory, also fewer than 16 bytes or without crossing a block boundary. [s390x loads and stores: `vec_xl`, `vec_xst`, `vec_load_len`, `vec_store_len`, `vec_load_len_r`, `vec_store_len_r` and `vec_load_bndry`](load-and-store-vec-xl-vec-xst-and-lengths.md).
- Open when lanes or 128-bit integers are added, subtracted, negated, averaged, reduced to a sum or bounded. [s390x vector add, subtract and lane sums](arithmetic/INDEX.md).
- Open when products are needed at lane size, for even or odd lanes, as high halves, without carries or combined with a third operand. [s390x vector multiplication](multiply/INDEX.md).
- Open when code combines, selects, counts, gathers or generates bits of a vector. [s390x vector bitwise logic and bit counting](bit-operations/INDEX.md).
- Open when lanes, a whole register or a pair of registers move left or right. [s390x vector shifts and rotates](shift-and-rotate/INDEX.md).
- Open when floating-point lanes should become whole numbers downward, upward or by dropping the fraction. [s390x rounding in a fixed direction: `vec_floor`, `vec_roundm`, `vec_ceil`, `vec_roundp`, `vec_trunc` and `vec_roundz`](rounding-down-up-and-toward-zero.md).
- Open when floating-point lanes should become the closest whole number, or follow the rounding mode that is set. [s390x rounding to nearest and in the current mode: `vec_round`, `vec_rint` and `vec_roundc`](rounding-to-nearest-and-in-the-current-mode.md).
- Open when lanes change between integer and float, between float formats or between widths. [s390x vector conversion, packing and unpacking](conversion/INDEX.md).
- Open when elements are inserted, extracted, repeated, interleaved, reversed or gathered from memory. [s390x vector permutes, splats and element access](permute/INDEX.md).
- Open when lanes are compared into a mask, floats are tested for NaN or class, or a branch depends on all or any lanes. [s390x comparisons, predicates and class tests](compare/INDEX.md).
- Open when text or arrays are scanned for a character, a set, a range, a substring or a terminating zero. [s390x vector string and range search](string-search/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
