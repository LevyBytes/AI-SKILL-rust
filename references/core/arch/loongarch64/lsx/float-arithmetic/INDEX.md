# LSX floating-point arithmetic

- Open when `f32` or `f64` lanes are summed or one vector is taken from another. [LSX floating-point add and subtract: `lsx_vfadd` and `lsx_vfsub`](vfadd-and-vfsub.md).
- Open when products or quotients of `f32` or `f64` lanes are needed. [LSX floating-point multiply and divide: `lsx_vfmul` and `lsx_vfdiv`](vfmul-and-vfdiv.md).
- Open when a product plus or minus a third operand is computed for `f32` or `f64` lanes, also with the result negated. [LSX floating-point multiply-add: `lsx_vfmadd`, `lsx_vfmsub`, `lsx_vfnmadd` and `lsx_vfnmsub`](vfmadd-vfmsub-vfnmadd-and-vfnmsub.md).
- Open when floating-point lanes need a root, one over the root or one over the value, computed in full or estimated with the `frecipe` target feature. [LSX square roots and reciprocals: `lsx_vfsqrt`, `lsx_vfrsqrt`, `lsx_vfrecip`, `lsx_vfrsqrte` and `lsx_vfrecipe`](vfsqrt-vfrsqrt-vfrecip-and-estimates.md).
- Open when the larger or smaller of two `f32` or `f64` lanes is kept, judged by value or by magnitude. [LSX floating-point maximum and minimum: `lsx_vfmax`, `lsx_vfmin`, `lsx_vfmaxa` and `lsx_vfmina`](vfmax-vfmin-vfmaxa-and-vfmina.md).
- Open when code must learn what class of number each `f32` or `f64` lane holds. [LSX floating-point classification: `lsx_vfclass`](vfclass-number-classes.md).
- Open when the base-2 exponent of `f32` or `f64` lanes is needed as a float. [LSX exponent of floating-point lanes: `lsx_vflogb`](vflogb-exponent.md).
- Open when lanes lose their fraction but stay floating point, going to nearest even, down, up, toward zero or in no named direction. [LSX rounding to whole floats: `lsx_vfrint`, `lsx_vfrintrne`, `lsx_vfrintrm`, `lsx_vfrintrp` and `lsx_vfrintrz`](vfrint-in-each-rounding-direction.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
