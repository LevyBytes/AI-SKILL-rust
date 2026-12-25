# LASX intrinsics

- Open when a vector is read from memory, written to it or filled with one value. [LASX loads, stores and constant vectors](load-store-and-fill/INDEX.md).
- Open when 256-bit vectors of integers are added, subtracted, multiplied, divided, averaged or bounded without changing the lane width. [LASX integer arithmetic](integer-arithmetic/INDEX.md).
- Open when integer lanes move left or right by some bits and keep their width, with or without rounding. [LASX shifts and rotates](shifts/INDEX.md).
- Open when code masks, blends, flips or counts bits in 256-bit vectors. [LASX bitwise logic and bit counting](bit-operations/INDEX.md).
- Open when integer results need lanes twice as wide as the inputs: sums, products, accumulation, sign or zero extension. [LASX widening integer operations](widening/INDEX.md).
- Open when wide integer lanes are scaled down and packed into lanes half as wide, truncated, rounded or clamped. [LASX shifts right that halve the lane width](narrowing-shifts/INDEX.md).
- Open when `f32` or `f64` lanes are added, multiplied, divided, bounded, classified or rounded to whole numbers, or need a square root or reciprocal. [LASX floating-point arithmetic](float-arithmetic/INDEX.md).
- Open when lanes change between integers and floats or between half, single and double precision. [LASX floating-point conversion](float-conversion/INDEX.md).
- Open when lanes are compared, or scalar code needs a mask, a position or a branch condition from a vector. [LASX comparisons, masks and branch tests](compare-and-test/INDEX.md).
- Open when lanes are inserted, extracted, repeated, interleaved or reordered. [LASX lane inserts, broadcasts and shuffles](permute/INDEX.md).
- Open when one or two 128-bit vectors should become a 256-bit vector. [LASX vectors from LSX vectors: `lasx_cast_128` and `lasx_concat_128` with their `_s` and `_d` forms](lsx-to-lasx-with-cast-128-and-concat-128-functions.md).
- Open when the low or high 128 bits of a 256-bit vector should be read or replaced. [Halves of a LASX vector: `lasx_extract_128_lo`, `lasx_extract_128_hi`, `lasx_insert_128_lo` and `lasx_insert_128_hi`](lsx-half-with-extract-128-and-insert-128-functions.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
