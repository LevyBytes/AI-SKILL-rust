# AltiVec and VSX intrinsics

- Open when a vector or a single element moves between memory and a register, aligned or unaligned. [AltiVec loads and stores](load-and-store/INDEX.md).
- Open when lanes are added, subtracted, multiplied, accumulated, averaged or reduced to a sum. [AltiVec arithmetic](arithmetic/INDEX.md).
- Open when lanes are compared into a mask, or a branch depends on all or any of them. [AltiVec comparisons and predicates](compare/INDEX.md).
- Open when code combines, selects or counts bits of 128-bit vectors. [AltiVec bitwise logic](bit-operations/INDEX.md).
- Open when lanes or a whole register move left or right by bits, bytes or words. [AltiVec shifts and rotates](shift-and-rotate/INDEX.md).
- Open when lanes change between integer and float, get narrower or wider, or lose their fraction. [AltiVec conversion, packing and rounding](convert-and-round/INDEX.md).
- Open when elements are inserted, extracted, repeated, interleaved or reordered. [AltiVec and VSX permutes, merges and splats](permute/INDEX.md).
- Open when code must read the VSCR into a vector. [AltiVec status and control register: `vec_mfvscr`](vec-mfvscr-status-register.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
