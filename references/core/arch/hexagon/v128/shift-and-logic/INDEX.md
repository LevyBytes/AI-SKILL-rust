# HVX 128-byte vector: shifts, logic and bit counting

- Open when halfword or word lanes shift left by a scalar or by the lanes of another vector, or are added to a total after the shift. [HVX 128-byte vector: left shifts with `vasl` and `vaslacc`](vasl-and-vaslacc.md).
- Open when signed halfword or word lanes shift right by a scalar or by the lanes of another vector, two word vectors narrow to halfwords, or the shifted value is added to a total. [HVX 128-byte vector: arithmetic right shifts with `vasr`, plain, and `vasracc` (`Q6_Vh_vasr_VhR`, `Q6_Vw_vasr_VwVw`)](vasr-and-vasracc.md).
- Open when words or halfwords shift right into lanes of half the width and must clamp, without rounding. [HVX 128-byte vector: narrowing right shifts with `vasr`, saturating (`Q6_Vub_vasr_VhVhR_sat`, `Q6_Vub_vasr_WuhVub_sat`)](vasr-saturating.md).
- Open when words or halfwords shift right into lanes of half the width with both `:rnd` and `:sat`. [HVX 128-byte vector: narrowing right shifts with `vasr`, rounding and saturating (`Q6_Vub_vasr_VhVhR_rnd_sat`, `Q6_Vub_vasr_WuhVub_rnd_sat`)](vasr-rounding-saturating.md).
- Open when unsigned byte, halfword or word lanes shift right by a scalar, or halfwords and words by the lanes of another vector. [HVX 128-byte vector: logical right shifts with `vlsr`](vlsr.md).
- Open when word lanes shift right by the lanes of another vector and the result goes into an existing `HvxVectorPair`. [HVX 128-byte vector: right shift into a pair with `vasrinto`](vasrinto.md).
- Open when each 32-bit lane rotates by the amount in the matching lane of another vector. [HVX 128-byte vector: rotating words right with `vrotr`](vrotr.md).
- Open when masking vector bits, keeping lanes a predicate marks, or going between `HvxVectorPred` and `HvxVector` with a scalar operand. [HVX 128-byte vector: bitwise AND on vectors, predicates and scalars with `vand` and `vandor`](vand-and-vandor.md).
- Open when merging, toggling or inverting the bits of whole vectors. [HVX 128-byte vector: bitwise `vor`, `vxor` and `vnot`](vor-vxor-and-vnot.md).
- Open when halfword or word lanes need their number of leading zeros, their `clb` count plus another vector, or their normalization amount. [HVX 128-byte vector: counting leading bits with `vcl0`, `vadd_vclb` and `vnormamt`](vcl0-vadd-vclb-and-vnormamt.md).
- Open when each 16-bit lane needs the number of ones it holds. [HVX 128-byte vector: set bits per halfword with `vpopcount`](vpopcount.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
