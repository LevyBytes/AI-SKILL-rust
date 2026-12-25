# AVX2 intrinsics

- Open when lanes are read from scattered indexes, or only selected integers are loaded or stored. [AVX2 masked loads, stores and gathers](load-store-and-gather/INDEX.md).
- Open when adding, subtracting, multiplying, averaging, or taking extremes, signs or absolute values of 256-bit integer vectors. [AVX2 integer arithmetic](integer-arithmetic/INDEX.md).
- Open when combining `__m256i` vectors bit by bit, or shifting their lanes by a constant, a shared count or per-lane counts. [AVX2 bitwise logic and shifts](logical-and-shift/INDEX.md).
- Open when marking equal or greater lanes, reading a mask as bits, or widening and narrowing packed integers. [AVX2 compares and integer width conversions](compare-and-convert/INDEX.md).
- Open when integer lanes of 256-bit vectors change position, are repeated, merged, read or replaced. [AVX2 shuffles, permutes, blends and broadcasts](shuffle-and-broadcast/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
