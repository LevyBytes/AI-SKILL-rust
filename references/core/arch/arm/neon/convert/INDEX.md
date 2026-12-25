# NEON: conversions, widening, narrowing and rounding

- Open when `f16` and `f32` lanes change into each other, or signed integers or fixed-point numbers become floats. [NEON `vcvt_f16_f32`, `vcvt_f32_f16`, `vcvt_f16_s16`, `vcvt_f32_s32` and `vcvt_n_f32_s32`: float width, and signed integers to floats](vcvt-f16-f32-and-signed-to-float.md).
- Open when unsigned integers or fixed-point numbers become `f16` or `f32` lanes. [NEON `vcvt_f16_u16`, `vcvt_f32_u32`, `vcvt_n_f16_u16` and `vcvt_n_f32_u32`: unsigned integers to floats](vcvt-unsigned-to-float.md).
- Open when `f16` or `f32` lanes become signed integers or fixed-point numbers, rounded toward zero. [NEON `vcvt_s16_f16`, `vcvt_s32_f32`, `vcvt_n_s16_f16` and `vcvt_n_s32_f32`: floats to signed integers](vcvt-float-to-signed.md).
- Open when `f16` or `f32` lanes become unsigned integers or fixed-point numbers, rounded toward zero. [NEON `vcvt_u16_f16`, `vcvt_u32_f32`, `vcvt_n_u16_f16` and `vcvt_n_u32_f32`: floats to unsigned integers](vcvt-float-to-unsigned.md).
- Open when `f16` or `f32` lanes lose their fraction, stay floats, and halves go to the even neighbour. [NEON `vrndn` and `vrndnq`: rounding floats to the nearest whole number, ties to even](vrndn-round-ties-to-even.md).
- Open when bytes, halfwords or words are sign- or zero-extended to twice the width. [NEON `vmovl`: widening integer lanes](vmovl-widen-lanes.md).
- Open when wide integers are narrowed without the saturation of `vqmovn`. [NEON `vmovn`: narrowing integer lanes to half the width](vmovn-narrow-lanes.md).
- Open when wide integers must clamp when they are narrowed, to a signed or an unsigned type. [NEON `vqmovn` and `vqmovun`: saturating narrowing](vqmovn-and-vqmovun-saturating-narrow.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
