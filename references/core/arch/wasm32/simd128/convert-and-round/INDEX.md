# WebAssembly SIMD conversion and rounding

- Open when two vectors of signed integers become one of half the lane size, clamped to a signed or unsigned range. [WebAssembly SIMD narrowing: `i8x16_narrow_i16x8`, `u8x16_narrow_i16x8`, `i16x8_narrow_i32x4` and `u16x8_narrow_i32x4`](narrow-i16x8-and-narrow-i32x4.md).
- Open when the lower or upper eight signed or unsigned bytes of a vector must be widened. [WebAssembly SIMD bytes to 16-bit lanes: `i16x8_extend_low_i8x16`, `i16x8_extend_high_i8x16` and the `u8x16` forms](extend-i8x16-and-extend-u8x16.md).
- Open when the lower or upper four signed or unsigned 16-bit integers of a vector must be widened. [WebAssembly SIMD halfwords to 32-bit lanes: `i32x4_extend_low_i16x8`, `i32x4_extend_high_i16x8` and the `u16x8` forms](extend-i16x8-and-extend-u16x8.md).
- Open when the lower or upper two signed or unsigned 32-bit integers of a vector must be widened. [WebAssembly SIMD words to 64-bit lanes: `i64x2_extend_low_i32x4`, `i64x2_extend_high_i32x4` and the `u32x4` forms](extend-i32x4-and-extend-u32x4.md).
- Open when `f32` or `f64` lanes become 32-bit integers, NaN should give 0 and values out of range the nearest integer. [WebAssembly SIMD float to integer: `i32x4_trunc_sat_f32x4`, `i32x4_trunc_sat_f64x2_zero` and the `u32x4` forms](trunc-sat-float-to-integer.md).
- Open when signed or unsigned 32-bit lanes become `f32` or `f64` values. [WebAssembly SIMD integer to float: `f32x4_convert_i32x4`, `f64x2_convert_low_i32x4` and the `u32x4` forms](convert-integer-to-float.md).
- Open when two lanes lose or gain floating-point precision. [WebAssembly SIMD conversion between `f32` and `f64`: `f32x4_demote_f64x2_zero` and `f64x2_promote_low_f32x4`](demote-f64x2-zero-and-promote-low-f32x4.md).
- Open when float lanes must become whole numbers, going up, down, toward zero or to nearest with ties to even. [WebAssembly SIMD rounding: `f32x4_ceil`, `f32x4_floor`, `f32x4_trunc`, `f32x4_nearest` and the `f64x2` forms](ceil-floor-trunc-and-nearest.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
