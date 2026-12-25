# AVX-512 FP16: casts between vector types

- Open when the bits of an `f64` vector are read as `f16` elements, or the other way round, without a conversion. [AVX-512 FP16: `castpd_ph` and `castph_pd`](castpd-ph-and-castph-pd.md).
- Open when the bits of an `f32` vector are read as `f16` elements, or the other way round, without a conversion. [AVX-512 FP16: `castps_ph` and `castph_ps`](castps-ph-and-castph-ps.md).
- Open when the bits of an integer vector are read as `f16` elements, or the other way round, without a conversion. [AVX-512 FP16: `castsi128_ph`, `castph_si128` and their 256-bit and 512-bit forms](castsi128-ph-and-castph-si128.md).
- Open when only the low 128 or 256 bits of a half-precision vector are used further. [AVX-512 FP16: `castph256_ph128`, `castph512_ph128` and `castph512_ph256`, the lower part](castph256-ph128-and-castph512-ph128.md).
- Open when a half-precision vector is passed as a wider type and the contents of the upper part do not matter. [AVX-512 FP16: `castph128_ph256`, `castph128_ph512` and `castph256_ph512`, widening with undefined upper elements](castph128-ph256-and-castph256-ph512.md).
- Open when a half-precision vector becomes a wider one and the new upper elements must be zero. [AVX-512 FP16: `zextph128_ph256`, `zextph256_ph512` and `zextph128_ph512`, widening with zeros](zextph128-and-zextph256.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
