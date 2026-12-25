# LSX floating-point conversion

- Open when two vectors narrow into one of half the precision, or upper or lower lanes widen to double the precision. [LSX conversion between float widths: `lsx_vfcvt`, `lsx_vfcvth` and `lsx_vfcvtl`](vfcvt-vfcvth-and-vfcvtl.md).
- Open when `f32` or `f64` lanes become signed or unsigned integers and the call should not fix a direction. [LSX float to integer without a named rounding mode: `lsx_vftint`, `lsx_vftintl` and `lsx_vftinth`](vftint-vftintl-and-vftinth.md).
- Open when `f32` or `f64` lanes become integers and the fraction is dropped. [LSX float to integer toward zero: `lsx_vftintrz`, `lsx_vftintrzl` and `lsx_vftintrzh`](vftintrz-toward-zero.md).
- Open when `f32` or `f64` lanes become the nearest integers. [LSX float to integer, ties to even: `lsx_vftintrne`, `lsx_vftintrnel` and `lsx_vftintrneh`](vftintrne-to-nearest-even.md).
- Open when the ceiling of `f32` or `f64` lanes is needed as integers. [LSX float to integer, rounding up: `lsx_vftintrp`, `lsx_vftintrpl` and `lsx_vftintrph`](vftintrp-toward-positive-infinity.md).
- Open when the floor of `f32` or `f64` lanes is needed as integers. [LSX float to integer, rounding down: `lsx_vftintrm`, `lsx_vftintrml` and `lsx_vftintrmh`](vftintrm-toward-negative-infinity.md).
- Open when signed or unsigned lanes become `f32` or `f64` values, also from the lower or upper half of a vector. [LSX integer to float: `lsx_vffint`, `lsx_vffintl` and `lsx_vffinth`](vffint-vffintl-and-vffinth.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
