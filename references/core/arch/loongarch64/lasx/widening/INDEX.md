# LASX widening integer operations

- Open when signed or unsigned lanes of two integer vectors are added horizontally and each sum gets twice the width. [LASX horizontal widening add: `lasx_xvhaddw`](xvhaddw-horizontal-add.md).
- Open when signed or unsigned lanes of two integer vectors are subtracted horizontally and each difference gets twice the width. [LASX horizontal widening subtract: `lasx_xvhsubw`](xvhsubw-horizontal-subtract.md).
- Open when integer sums could overflow their lanes, including sums of unsigned and signed operands. [LASX widening add of even or odd lanes: `lasx_xvaddwev` and `lasx_xvaddwod`](xvaddwev-and-xvaddwod.md).
- Open when signed or unsigned integer differences could overflow their lanes. [LASX widening subtract of even or odd lanes: `lasx_xvsubwev` and `lasx_xvsubwod`](xvsubwev-and-xvsubwod.md).
- Open when full integer products are needed, including products of unsigned and signed operands. [LASX widening multiply of even or odd lanes: `lasx_xvmulwev` and `lasx_xvmulwod`](xvmulwev-and-xvmulwod.md).
- Open when full integer products are added to an accumulator of twice the width, as in dot products. [LASX widening multiply-accumulate of even or odd lanes: `lasx_xvmaddwev` and `lasx_xvmaddwod`](xvmaddwev-and-xvmaddwod.md).
- Open when upper integer lanes must grow to twice their size, or a low doubleword to a quadword. [LASX sign and zero extension: `lasx_xvexth` and `lasx_xvextl`](xvexth-and-xvextl.md).
- Open when lower integer lanes grow to twice their size and move left by a constant. [LASX extension with a shift left: `lasx_xvsllwil`](xvsllwil-extend-and-shift-left.md).
- Open when signed bytes, halfwords or words must become lanes two, four or eight times as wide. [LASX sign extension to wider lanes: `lasx_vext2xv_h_b` to `lasx_vext2xv_d_b`](vext2xv-sign-extension.md).
- Open when unsigned bytes, halfwords or words must become lanes two, four or eight times as wide. [LASX zero extension to wider lanes: `lasx_vext2xv_hu_bu` to `lasx_vext2xv_du_bu`](vext2xv-zero-extension.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
