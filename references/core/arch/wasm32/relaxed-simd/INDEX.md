# WebAssembly relaxed SIMD intrinsics

- Open when a byte table lookup may give either of two results for indices from 16 to 127. [WebAssembly relaxed swizzle: `i8x16_relaxed_swizzle`](relaxed-swizzle.md).
- Open when floats are truncated to 32-bit integers and NaN or out-of-range lanes cannot occur or do not matter. [WebAssembly relaxed float to integer: `i32x4_relaxed_trunc_f32x4`, `i32x4_relaxed_trunc_f64x2_zero` and the `u32x4` forms](relaxed-trunc-f32x4-and-f64x2-zero.md).
- Open when a product is added to or subtracted from a third vector and one or two roundings are both acceptable. [WebAssembly relaxed multiply-add: `f32x4_relaxed_madd`, `f32x4_relaxed_nmadd` and the `f64x2` forms](relaxed-madd-and-relaxed-nmadd.md).
- Open when all bits of each mask lane are equal, so a bit select and a test of the high bit agree. [WebAssembly relaxed lane select: `i8x16_relaxed_laneselect` to `i64x2_relaxed_laneselect`](relaxed-laneselect.md).
- Open when float lanes are bounded and the result for NaN or signed zeros may differ between engines. [WebAssembly relaxed minimum and maximum: `f32x4_relaxed_min`, `f32x4_relaxed_max` and the `f64x2` forms](relaxed-min-and-relaxed-max.md).
- Open when 16-bit fixed-point lanes are scaled and `i16::MIN` times itself cannot occur or may give either limit. [WebAssembly relaxed Q15 multiply: `i16x8_relaxed_q15mulr`](relaxed-q15mulr.md).
- Open when signed bytes are multiplied by 7-bit values and neighboring products are summed, with or without an accumulator. [WebAssembly relaxed dot product: `i16x8_relaxed_dot_i8x16_i7x16` and `i32x4_relaxed_dot_i8x16_i7x16_add`](relaxed-dot-i8x16-i7x16-and-add.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
