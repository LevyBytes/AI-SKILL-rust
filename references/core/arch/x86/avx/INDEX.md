# AVX intrinsics

- Open when 256-bit vectors move to or from memory, whole, in halves, masked, broadcast or non-temporal. [AVX loads and stores](load-and-store/INDEX.md).
- Open when a 256-bit vector is built from scalars, halves or zeros, or reinterpreted, narrowed or extended as another type. [AVX vector construction and casts](set-and-cast/INDEX.md).
- Open when computing with `__m256` or `__m256d` lanes: sums, products, quotients, roots, extremes, rounding and dot products. [AVX float arithmetic](float-arithmetic/INDEX.md).
- Open when comparing float lanes by predicate, combining masks, or branching on the bits of a 256-bit vector. [AVX compares, tests and bitwise logic](compare-and-logical/INDEX.md).
- Open when lanes change between `i32`, `f32` and `f64`, or the first element is returned as a scalar. [AVX conversions](convert/INDEX.md).
- Open when float lanes change position, two vectors are merged, or a lane or 128-bit half is read or replaced. [AVX shuffles, blends and lane access](shuffle-and-blend/INDEX.md).
- Open when all YMM registers, or only their upper halves, are zeroed, or when asking whether that affects program state. [AVX: clearing YMM registers with `_mm256_zeroall` and `_mm256_zeroupper`](zeroall-and-zeroupper.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
