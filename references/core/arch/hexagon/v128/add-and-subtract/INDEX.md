# HVX 128-byte vector: addition, subtraction, averages and absolute differences

- Open when summing byte, halfword or word lanes of vectors or vector pairs without saturation, or widening the sums of bytes or halfwords into a pair. [HVX 128-byte vector: integer `vadd`, plain (`Q6_Vb_vadd_VbVb`, `Q6_Vw_vadd_VwVw`, `Q6_Wh_vadd_VubVub`)](vadd-integer-lanes-plain.md).
- Open when signed or unsigned lane sums must clamp, including the word form that takes a carry from a predicate. [HVX 128-byte vector: integer `vadd` on single vectors, saturating (`Q6_Vh_vadd_VhVh_sat`, `Q6_Vub_vadd_VubVb_sat`, `Q6_Vw_vadd_VwVwQ_carry_sat`)](vadd-integer-lanes-saturating.md).
- Open when two `HvxVectorPair` values are added and signed or unsigned lanes must clamp. [HVX 128-byte vector: integer `vadd` on vector pairs, saturating (`Q6_Wh_vadd_WhWh_sat`, `Q6_Wub_vadd_WubWub_sat`)](vadd-vector-pairs-saturating.md).
- Open when sums of byte or halfword lanes are added to double-width totals in a vector pair. [HVX 128-byte vector: widening add-accumulate with `vaddacc`](vaddacc.md).
- Open when taking differences of byte, halfword or word lanes without saturation, or widening the differences of bytes or halfwords into a pair. [HVX 128-byte vector: integer `vsub`, plain (`Q6_Vb_vsub_VbVb`, `Q6_Vw_vsub_VwVw`, `Q6_Wh_vsub_VubVub`)](vsub-integer-lanes-plain.md).
- Open when signed or unsigned lane differences must clamp. [HVX 128-byte vector: integer `vsub` on single vectors, saturating (`Q6_Vh_vsub_VhVh_sat`, `Q6_Vub_vsub_VubVb_sat`)](vsub-integer-lanes-saturating.md).
- Open when two `HvxVectorPair` values are subtracted and signed or unsigned lanes must clamp. [HVX 128-byte vector: integer `vsub` on vector pairs, saturating (`Q6_Wh_vsub_WhWh_sat`, `Q6_Wub_vsub_WubWub_sat`)](vsub-vector-pairs-saturating.md).
- Open when averaging two signed or unsigned byte, halfword or word vectors, plain or rounded. [HVX 128-byte vector: averages with `vavg`](vavg.md).
- Open when averaging one byte, halfword or word vector with the negative of another. [HVX 128-byte vector: negative averages with `vnavg`](vnavg.md).
- Open when signed integer, `hf`, `sf` or `f8` lanes need their magnitude, with saturating integer forms. [HVX 128-byte vector: absolute values with `vabs`](vabs.md).
- Open when measuring how far apart two vectors are lane by lane, as an unsigned result. [HVX 128-byte vector: absolute differences with `vabsdiff`](vabsdiff.md).
- Open when a vector pair is compared with unsigned bytes or halfwords in a scalar register and the distances are summed into words, fresh or accumulated. [HVX 128-byte vector: sums of absolute differences with `vdsad`, `vdsadacc`, `vrsad` and `vrsadacc`](vdsad-and-vrsad.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
