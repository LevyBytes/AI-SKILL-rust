# AArch64 vector types and SVE operand enums

- Open when NEON code holds one or two `f64` lanes, or several such vectors together. [AArch64 types `float64x1_t`, `float64x2_t`, `float64x1x2_t` to `float64x1x4_t` and `float64x2x2_t`](float64x1-float64x2-and-tuples.md).
- Open when SVE code names a predicate or a scalable vector of 8- to 32-bit lanes. [AArch64 types `float64x2x3_t`, `float64x2x4_t`, `svbool_t`, `svint8_t`, `svuint8_t`, `svint16_t`, `svuint16_t`, `svfloat32_t` and `svint32_t`](float64x2x3-svbool-and-svint8-to-svint32.md).
- Open when SVE code names a scalable vector of `u32` or 64-bit lanes, or two vectors loaded together. [AArch64 types `svuint32_t`, `svfloat64_t`, `svint64_t`, `svuint64_t` and the pairs `svint8x2_t` to `svint32x2_t`](svuint32-to-svuint64-and-two-vector-tuples.md).
- Open when SVE code passes two vectors of 64-bit lanes or three of smaller lanes as one value. [AArch64 types `svuint32x2_t`, `svfloat64x2_t`, `svint64x2_t`, `svuint64x2_t` and the triples `svint8x3_t` to `svint32x3_t`](svuint32x2-pairs-and-svint8x3-triples.md).
- Open when SVE code passes three vectors of 64-bit lanes or four of smaller lanes as one value. [AArch64 types `svuint32x3_t`, `svfloat64x3_t`, `svint64x3_t`, `svuint64x3_t` and the quads `svint8x4_t` to `svint32x4_t`](svuint32x3-triples-and-svint8x4-quads.md).
- Open when SVE code passes four vectors of `u32` or 64-bit lanes as one value. [AArch64 types `svuint32x4_t`, `svfloat64x4_t`, `svint64x4_t` and `svuint64x4_t`](svuint32x4-to-svuint64x4-quads.md).
- Open when an SVE predicate or count should cover a fixed number, a power of two, a multiple or all of the lanes. [AArch64 enum `svpattern`: how many lanes a `PTRUE` predicate covers](svpattern-ptrue-patterns.md).
- Open when an SVE prefetch must name load or store, the cache level and whether data is kept or streamed. [AArch64 enum `svprfop`: what an SVE prefetch prepares for](svprfop-prefetch-operations.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
