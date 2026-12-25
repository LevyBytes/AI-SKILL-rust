# WebAssembly SIMD loads and stores

- Open when 16 bytes are read from any address, aligned or not. [WebAssembly SIMD load: `v128_load`](v128-load.md).
- Open when 16 bytes are written to any address, aligned or not. [WebAssembly SIMD store: `v128_store`](v128-store.md).
- Open when eight signed or unsigned bytes are read and widened at once. [WebAssembly SIMD load of bytes as 16-bit lanes: `i16x8_load_extend_i8x8` and `i16x8_load_extend_u8x8`](load-extend-i8x8-and-load-extend-u8x8.md).
- Open when four signed or unsigned 16-bit integers are read and widened at once. [WebAssembly SIMD load of halfwords as 32-bit lanes: `i32x4_load_extend_i16x4` and `i32x4_load_extend_u16x4`](load-extend-i16x4-and-load-extend-u16x4.md).
- Open when two signed or unsigned 32-bit integers are read and widened at once. [WebAssembly SIMD load of words as 64-bit lanes: `i64x2_load_extend_i32x2` and `i64x2_load_extend_u32x2`](load-extend-i32x2-and-load-extend-u32x2.md).
- Open when one number in memory must fill a whole vector. [WebAssembly SIMD load and broadcast: `v128_load8_splat`, `v128_load16_splat`, `v128_load32_splat` and `v128_load64_splat`](load-splat-one-value-to-all-lanes.md).
- Open when only four or eight bytes may be read and the rest of the vector must be cleared. [WebAssembly SIMD load of one value with zeros: `v128_load32_zero` and `v128_load64_zero`](load32-zero-and-load64-zero.md).
- Open when a value in memory replaces a single element and the others stay. [WebAssembly SIMD load into one lane: `v128_load8_lane`, `v128_load16_lane`, `v128_load32_lane` and `v128_load64_lane`](load-lane-from-memory.md).
- Open when a single element is written out, as at the end of a buffer. [WebAssembly SIMD store of one lane: `v128_store8_lane`, `v128_store16_lane`, `v128_store32_lane` and `v128_store64_lane`](store-lane-to-memory.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
