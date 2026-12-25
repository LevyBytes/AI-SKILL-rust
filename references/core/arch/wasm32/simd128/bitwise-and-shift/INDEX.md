# WebAssembly SIMD bitwise logic and shifts

- Open when masks are applied, merged, toggled or inverted across whole vectors. [WebAssembly SIMD bitwise logic: `v128_and`, `v128_or`, `v128_xor`, `v128_not` and `v128_andnot`](v128-and-or-xor-not-and-andnot.md).
- Open when a mask decides which of two vectors each result bit comes from, as in a branch-free blend. [WebAssembly SIMD bit select: `v128_bitselect`](v128-bitselect.md).
- Open when the one bits of each byte must be counted. [WebAssembly SIMD population count: `i8x16_popcnt`](popcnt-population-count.md).
- Open when all integer lanes are scaled up by the same power of two. [WebAssembly SIMD shift left: `i8x16_shl` to `i64x2_shl`](shl-shift-left.md).
- Open when all integer lanes are scaled down by the same power of two, keeping the sign or filling with zeros. [WebAssembly SIMD shift right: `i8x16_shr` to `u64x2_shr`](shr-shift-right.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
