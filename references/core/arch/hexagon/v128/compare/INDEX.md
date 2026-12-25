# HVX 128-byte vector: comparisons, minimum and maximum

- Open when byte, halfword or word lanes that match should set a new predicate. [HVX 128-byte vector: equality with `vcmp_eq`](vcmp-eq.md).
- Open when byte, halfword or word lanes must match and also satisfy an earlier condition. [HVX 128-byte vector: equality ANDed into a predicate with `vcmp_eqand`](vcmp-eqand.md).
- Open when byte, halfword or word lanes that match should join those an earlier compare marked. [HVX 128-byte vector: equality ORed into a predicate with `vcmp_eqor`](vcmp-eqor.md).
- Open when byte, halfword or word lanes that match should flip their bits in an existing mask. [HVX 128-byte vector: equality XORed into a predicate with `vcmp_eqxacc`](vcmp-eqxacc.md).
- Open when signed, unsigned, `hf` or `sf` lanes greater than those of another vector should set a new predicate. [HVX 128-byte vector: greater-than with `vcmp_gt`](vcmp-gt.md).
- Open when signed or unsigned lanes must exceed those of another vector and also satisfy an earlier condition. [HVX 128-byte vector: integer greater-than ANDed into a predicate with `vcmp_gtand`](vcmp-gtand-integer-lanes.md).
- Open when `hf` or `sf` lanes must exceed those of another vector and also satisfy an earlier condition. [HVX 128-byte vector: float greater-than ANDed into a predicate with `vcmp_gtand`](vcmp-gtand-float-lanes.md).
- Open when signed or unsigned lanes that exceed another vector should join those an earlier compare marked. [HVX 128-byte vector: integer greater-than ORed into a predicate with `vcmp_gtor`](vcmp-gtor-integer-lanes.md).
- Open when `hf` or `sf` lanes that exceed another vector should join those an earlier compare marked. [HVX 128-byte vector: float greater-than ORed into a predicate with `vcmp_gtor`](vcmp-gtor-float-lanes.md).
- Open when signed or unsigned lanes that exceed another vector should flip their bits in an existing mask. [HVX 128-byte vector: integer greater-than XORed into a predicate with `vcmp_gtxacc`](vcmp-gtxacc-integer-lanes.md).
- Open when `hf` or `sf` lanes that exceed another vector should flip their bits in an existing mask. [HVX 128-byte vector: float greater-than XORed into a predicate with `vcmp_gtxacc`](vcmp-gtxacc-float-lanes.md).
- Open when keeping the larger of two signed, unsigned, `hf` or `sf` lanes in each position. [HVX 128-byte vector: maximum with `vmax`](vmax.md).
- Open when keeping the smaller of two signed, unsigned, `hf` or `sf` lanes in each position. [HVX 128-byte vector: minimum with `vmin`](vmin.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
