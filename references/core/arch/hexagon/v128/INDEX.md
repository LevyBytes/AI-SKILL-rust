# HVX intrinsics for 128-byte vectors (`core::arch::hexagon::v128`)

- Open when enabling `hvx-length128b` and an `hvxv60` to `hvxv79` target feature, or decoding the `V`, `W`, `Q` and `R` letters of a `Q6_` name. [`core::arch::hexagon::v128`: HVX 128-byte mode, naming and versions](v128-module.md).
- Open when declaring vector, double-width or predicate values and checking their size in bits and the traits they implement. [HVX 128-byte types `HvxVector`, `HvxVectorPair` and `HvxVectorPred`](hvxvector-hvxvectorpair-and-hvxvectorpred.md).
- Open when adding, subtracting or averaging the integer lanes of HVX vectors, taking absolute values, or summing absolute differences. [HVX 128-byte vector: addition, subtraction, averages and absolute differences](add-and-subtract/INDEX.md).
- Open when multiplying HVX byte, halfword or word lanes by another vector or by a scalar register, with widening, reduction or accumulation. [HVX 128-byte vector: integer multiplication and dot products](multiply/INDEX.md).
- Open when HVX code adds, subtracts, multiplies, negates or bounds `hf`, `sf`, `qf16` or `qf32` lanes; `vcmp`, `vabs`, `vmax` and `vdmpy` on floats are listed with the integer forms. [HVX 128-byte vector: float and qfloat arithmetic](floating-point/INDEX.md).
- Open when comparing HVX lanes into a predicate, folding a compare into an existing one, or keeping the larger or smaller lane. [HVX 128-byte vector: comparisons, minimum and maximum](compare/INDEX.md).
- Open when code builds a `Q` mask from a scalar, combines masks, or lets one select, count, add or subtract lanes; compares that produce masks are in the comparison folder. [HVX 128-byte vector: making and using `HvxVectorPred` masks](predicates/INDEX.md).
- Open when shifting or rotating HVX lanes, narrowing with a shift, applying bitwise logic to whole vectors, or counting bits per lane. [HVX 128-byte vector: shifts, logic and bit counting](shift-and-logic/INDEX.md).
- Open when changing lane width or type: float to integer and back, `qf` to `hf` or `sf`, sign or zero extension, and saturating or rounding to half the width. [HVX 128-byte vector: float conversion, extension, saturation and rounding](convert/INDEX.md).
- Open when rearranging HVX lanes: broadcast, extract, align, rotate, interleave, deal, pack, unpack, table lookup, or splitting and joining vector pairs. [HVX 128-byte vector: permutes, lookups, packing and element moves](shuffle/INDEX.md).
- Open when lanes are loaded from or stored to memory at offsets held in a vector, or a predicate decides what `vmem` stores. [HVX 128-byte vector: gather, scatter and predicated stores](memory-access/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
