# WebAssembly SIMD vector creation, lane access and shuffles

- Open when 8-bit integer values are listed lane by lane. [WebAssembly SIMD vector of 16 bytes: `i8x16` and `u8x16`](i8x16-and-u8x16-constructors.md).
- Open when 16-bit integer values are listed lane by lane. [WebAssembly SIMD vector of eight halfwords: `i16x8` and `u16x8`](i16x8-and-u16x8-constructors.md).
- Open when 32-bit or 64-bit integer values are listed lane by lane. [WebAssembly SIMD vector of words or doublewords: `i32x4`, `u32x4`, `i64x2` and `u64x2`](i32x4-u32x4-i64x2-and-u64x2-constructors.md).
- Open when floating-point values are listed lane by lane. [WebAssembly SIMD vector of floats: `f32x4` and `f64x2`](f32x4-and-f64x2-constructors.md).
- Open when one scalar variable must fill every element. [WebAssembly SIMD broadcast: `i8x16_splat` to `f64x2_splat`](splat-scalar-to-all-lanes.md).
- Open when a single element must be read out as a scalar integer or float. [WebAssembly SIMD lane extraction: `i8x16_extract_lane` to `f64x2_extract_lane`](extract-lane.md).
- Open when a single element takes a new scalar and the others stay. [WebAssembly SIMD lane replacement: `i8x16_replace_lane` to `f64x2_replace_lane`](replace-lane.md).
- Open when elements of two vectors are interleaved, reversed or picked in an order known at compile time. [WebAssembly SIMD shuffle: `i8x16_shuffle`, `i16x8_shuffle`, `i32x4_shuffle` and `i64x2_shuffle`](shuffle-by-constant-indices.md).
- Open when bytes are looked up in an order held in another vector, as in a 16-entry table. [WebAssembly SIMD swizzle: `i8x16_swizzle`](swizzle-by-variable-indices.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
