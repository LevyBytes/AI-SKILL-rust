# WebAssembly SIMD comparisons and tests

- Open when each integer or float lane should become all ones where two vectors match. [WebAssembly SIMD equality: `i8x16_eq` to `f64x2_eq`](eq-lane-equality.md).
- Open when each integer or float lane should become all ones where two vectors differ. [WebAssembly SIMD inequality: `i8x16_ne` to `f64x2_ne`](ne-lane-inequality.md).
- Open when a mask must mark signed, unsigned or float lanes strictly below those of another vector. [WebAssembly SIMD less-than: `i8x16_lt` to `f64x2_lt`](lt-lane-less-than.md).
- Open when a mask must mark signed, unsigned or float lanes strictly above those of another vector. [WebAssembly SIMD greater-than: `i8x16_gt` to `f64x2_gt`](gt-lane-greater-than.md).
- Open when a mask must mark signed, unsigned or float lanes at or below those of another vector. [WebAssembly SIMD less-than-or-equal: `i8x16_le` to `f64x2_le`](le-lane-less-or-equal.md).
- Open when a mask must mark signed, unsigned or float lanes at or above those of another vector. [WebAssembly SIMD greater-than-or-equal: `i8x16_ge` to `f64x2_ge`](ge-lane-greater-or-equal.md).
- Open when scalar code asks whether some bit is set, or whether no lane is zero. [WebAssembly SIMD branch tests: `v128_any_true` and `i8x16_all_true` to `i64x2_all_true`](any-true-and-all-true.md).
- Open when a comparison result must become an integer with one bit per lane, for example to find the first match. [WebAssembly SIMD scalar mask from lanes: `i8x16_bitmask` to `i64x2_bitmask`](bitmask-of-lane-signs.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
