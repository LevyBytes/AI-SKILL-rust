# LSX bitwise logic and bit counting

- Open when two vectors are combined bit by bit, also with one operand or the result inverted. [LSX whole-vector logic: `lsx_vand`, `lsx_vandn`, `lsx_vor`, `lsx_vorn`, `lsx_vnor` and `lsx_vxor`](vand-vor-vxor-and-complements.md).
- Open when the same 8-bit immediate masks, sets or flips bits in every byte. [LSX byte logic with a constant: `lsx_vandi_b`, `lsx_vori_b`, `lsx_vnori_b` and `lsx_vxori_b`](vandi-vori-vnori-and-vxori.md).
- Open when a mask decides for each result bit which of two sources it comes from, as in a branch-free blend. [LSX bit select: `lsx_vbitsel_v` and `lsx_vbitseli_b`](vbitsel-and-vbitseli.md).
- Open when one bit per integer lane changes and another vector gives its position. [LSX single-bit clear, set and flip: `lsx_vbitclr`, `lsx_vbitset` and `lsx_vbitrev`](vbitclr-vbitset-and-vbitrev.md).
- Open when the same bit changes in every integer lane and an immediate names it. [LSX single-bit clear, set and flip at a constant position: `lsx_vbitclri`, `lsx_vbitseti` and `lsx_vbitrevi`](vbitclri-vbitseti-and-vbitrevi.md).
- Open when the one bits of each integer lane must be counted. [LSX population count: `lsx_vpcnt`](vpcnt-population-count.md).
- Open when the run of equal bits at the top of each integer lane must be measured. [LSX count of leading zeros or ones: `lsx_vclz` and `lsx_vclo`](vclz-and-vclo.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
