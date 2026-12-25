# LASX bitwise logic and bit counting

- Open when two vectors are combined bit by bit, also with one operand or the result inverted. [LASX whole-vector logic: `lasx_xvand`, `lasx_xvandn`, `lasx_xvor`, `lasx_xvorn`, `lasx_xvnor` and `lasx_xvxor`](xvand-xvor-xvxor-and-complements.md).
- Open when the same 8-bit immediate masks, sets or flips bits in every byte. [LASX byte logic with a constant: `lasx_xvandi_b`, `lasx_xvori_b`, `lasx_xvnori_b` and `lasx_xvxori_b`](xvandi-xvori-xvnori-and-xvxori.md).
- Open when a mask decides for each result bit which of two sources it comes from, as in a branch-free blend. [LASX bit select: `lasx_xvbitsel_v` and `lasx_xvbitseli_b`](xvbitsel-and-xvbitseli.md).
- Open when one bit per integer lane changes and another vector gives its position. [LASX single-bit clear, set and flip: `lasx_xvbitclr`, `lasx_xvbitset` and `lasx_xvbitrev`](xvbitclr-xvbitset-and-xvbitrev.md).
- Open when the same bit changes in every integer lane and an immediate names it. [LASX single-bit clear, set and flip at a constant position: `lasx_xvbitclri`, `lasx_xvbitseti` and `lasx_xvbitrevi`](xvbitclri-xvbitseti-and-xvbitrevi.md).
- Open when the one bits of each integer lane must be counted. [LASX population count: `lasx_xvpcnt`](xvpcnt-population-count.md).
- Open when the run of equal bits at the top of each integer lane must be measured. [LASX count of leading zeros or ones: `lasx_xvclz` and `lasx_xvclo`](xvclz-and-xvclo.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
