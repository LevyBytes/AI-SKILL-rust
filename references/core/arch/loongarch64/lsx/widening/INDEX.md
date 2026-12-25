# LSX widening integer operations

- Open when signed or unsigned lanes of two integer vectors are added horizontally and each sum gets twice the width. [LSX horizontal widening add: `lsx_vhaddw`](vhaddw-horizontal-add.md).
- Open when signed or unsigned lanes of two integer vectors are subtracted horizontally and each difference gets twice the width. [LSX horizontal widening subtract: `lsx_vhsubw`](vhsubw-horizontal-subtract.md).
- Open when integer sums could overflow their lanes, including sums of unsigned and signed operands. [LSX widening add of even or odd lanes: `lsx_vaddwev` and `lsx_vaddwod`](vaddwev-and-vaddwod.md).
- Open when signed or unsigned integer differences could overflow their lanes. [LSX widening subtract of even or odd lanes: `lsx_vsubwev` and `lsx_vsubwod`](vsubwev-and-vsubwod.md).
- Open when full integer products are needed, including products of unsigned and signed operands. [LSX widening multiply of even or odd lanes: `lsx_vmulwev` and `lsx_vmulwod`](vmulwev-and-vmulwod.md).
- Open when full integer products are added to an accumulator of twice the width, as in dot products. [LSX widening multiply-accumulate of even or odd lanes: `lsx_vmaddwev` and `lsx_vmaddwod`](vmaddwev-and-vmaddwod.md).
- Open when upper integer lanes must grow to twice their size, or a low doubleword to a quadword. [LSX sign and zero extension: `lsx_vexth` and `lsx_vextl`](vexth-and-vextl.md).
- Open when lower integer lanes grow to twice their size and move left by a constant. [LSX extension with a shift left: `lsx_vsllwil`](vsllwil-extend-and-shift-left.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
