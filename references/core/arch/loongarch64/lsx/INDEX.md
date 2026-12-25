# LSX intrinsics

- Open when a vector is read from memory, written to it or filled with one value. [LSX loads, stores and constant vectors](load-store-and-fill/INDEX.md).
- Open when 128-bit vectors of integers are added, subtracted, multiplied, divided, averaged or bounded without changing the lane width. [LSX integer arithmetic](integer-arithmetic/INDEX.md).
- Open when integer lanes move left or right by some bits and keep their width, with or without rounding. [LSX shifts and rotates](shifts/INDEX.md).
- Open when code masks, blends, flips or counts bits in 128-bit vectors. [LSX bitwise logic and bit counting](bit-operations/INDEX.md).
- Open when integer results need lanes twice as wide as the inputs: sums, products, accumulation, sign or zero extension. [LSX widening integer operations](widening/INDEX.md).
- Open when wide integer lanes are scaled down and packed into lanes half as wide, truncated, rounded or clamped. [LSX shifts right that halve the lane width](narrowing-shifts/INDEX.md).
- Open when `f32` or `f64` lanes are added, multiplied, divided, bounded, classified or rounded to whole numbers, or need a square root or reciprocal. [LSX floating-point arithmetic](float-arithmetic/INDEX.md).
- Open when lanes change between integers and floats or between half, single and double precision. [LSX floating-point conversion](float-conversion/INDEX.md).
- Open when lanes are compared, or scalar code needs a mask, a position or a branch condition from a vector. [LSX comparisons, masks and branch tests](compare-and-test/INDEX.md).
- Open when lanes are inserted, extracted, repeated, interleaved or reordered. [LSX lane inserts, broadcasts and shuffles](permute/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
