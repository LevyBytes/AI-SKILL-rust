# HVX 128-byte vector: float conversion, extension, saturation and rounding

- Open when byte or halfword lanes of one vector widen into a vector pair. [HVX 128-byte vector: sign and zero extension with `vsxt` and `vzxt`](vsxt-and-vzxt.md).
- Open when the lanes of two vectors should clamp to a smaller type in one, from halfwords, words or doublewords. [HVX 128-byte vector: saturating to half the width with `vsat` and `vsatdw`](vsat-and-vsatdw.md).
- Open when two vectors of words or halfwords are rounded into one with saturation. [HVX 128-byte vector: rounding to half the width with `vround`](vround.md).
- Open when a `qf16` or `qf32` result must return to `hf` or `sf`, when integers and floats of one width convert, or when a vector or pair is copied. [HVX 128-byte vector: copying and converting assignments with `Q6_V_equals_V`, `Q6_Vsf_equals_Vqf32` and `Q6_Vw_equals_Vsf`](equals-copy-and-qfloat-to-hf-or-sf.md).
- Open when byte or halfword lanes become `hf`, `hf` lanes become integers or `sf`, two `sf` vectors narrow to `hf`, or `f8` widens. [HVX 128-byte vector: converting between floats and integers with `vcvt`](vcvt.md).
- Open when signed or unsigned byte lanes widen to half precision through the second form of `vcvt`. [HVX 128-byte vector: converting bytes to `hf` with `vcvt2`](vcvt2.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
