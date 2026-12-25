# LASX floating-point conversion

- Open when two vectors narrow into one of half the precision, or upper or lower lanes widen to double the precision. [LASX conversion between float widths: `lasx_xvfcvt`, `lasx_xvfcvth` and `lasx_xvfcvtl`](xvfcvt-xvfcvth-and-xvfcvtl.md).
- Open when `f32` or `f64` lanes become signed or unsigned integers and the call should not fix a direction. [LASX float to integer without a named rounding mode: `lasx_xvftint`, `lasx_xvftintl` and `lasx_xvftinth`](xvftint-xvftintl-and-xvftinth.md).
- Open when `f32` or `f64` lanes become integers and the fraction is dropped. [LASX float to integer toward zero: `lasx_xvftintrz`, `lasx_xvftintrzl` and `lasx_xvftintrzh`](xvftintrz-toward-zero.md).
- Open when `f32` or `f64` lanes become the nearest integers. [LASX float to integer, ties to even: `lasx_xvftintrne`, `lasx_xvftintrnel` and `lasx_xvftintrneh`](xvftintrne-to-nearest-even.md).
- Open when the ceiling of `f32` or `f64` lanes is needed as integers. [LASX float to integer, rounding up: `lasx_xvftintrp`, `lasx_xvftintrpl` and `lasx_xvftintrph`](xvftintrp-toward-positive-infinity.md).
- Open when the floor of `f32` or `f64` lanes is needed as integers. [LASX float to integer, rounding down: `lasx_xvftintrm`, `lasx_xvftintrml` and `lasx_xvftintrmh`](xvftintrm-toward-negative-infinity.md).
- Open when signed or unsigned lanes become `f32` or `f64` values, also from the lower or upper half of a vector. [LASX integer to float: `lasx_xvffint`, `lasx_xvffintl` and `lasx_xvffinth`](xvffint-xvffintl-and-xvffinth.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
