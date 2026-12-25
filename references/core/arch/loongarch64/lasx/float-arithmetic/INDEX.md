# LASX floating-point arithmetic

- Open when `f32` or `f64` lanes are summed or one vector is taken from another. [LASX floating-point add and subtract: `lasx_xvfadd` and `lasx_xvfsub`](xvfadd-and-xvfsub.md).
- Open when products or quotients of `f32` or `f64` lanes are needed. [LASX floating-point multiply and divide: `lasx_xvfmul` and `lasx_xvfdiv`](xvfmul-and-xvfdiv.md).
- Open when a product plus or minus a third operand is computed for `f32` or `f64` lanes, also with the result negated. [LASX floating-point multiply-add: `lasx_xvfmadd`, `lasx_xvfmsub`, `lasx_xvfnmadd` and `lasx_xvfnmsub`](xvfmadd-xvfmsub-xvfnmadd-and-xvfnmsub.md).
- Open when floating-point lanes need a root, one over the root or one over the value, computed in full or estimated with the `frecipe` target feature. [LASX square roots and reciprocals: `lasx_xvfsqrt`, `lasx_xvfrsqrt`, `lasx_xvfrecip`, `lasx_xvfrsqrte` and `lasx_xvfrecipe`](xvfsqrt-xvfrsqrt-xvfrecip-and-estimates.md).
- Open when the larger or smaller of two `f32` or `f64` lanes is kept, judged by value or by magnitude. [LASX floating-point maximum and minimum: `lasx_xvfmax`, `lasx_xvfmin`, `lasx_xvfmaxa` and `lasx_xvfmina`](xvfmax-xvfmin-xvfmaxa-and-xvfmina.md).
- Open when code must learn what class of number each `f32` or `f64` lane holds. [LASX floating-point classification: `lasx_xvfclass`](xvfclass-number-classes.md).
- Open when the base-2 exponent of `f32` or `f64` lanes is needed as a float. [LASX exponent of floating-point lanes: `lasx_xvflogb`](xvflogb-exponent.md).
- Open when lanes lose their fraction but stay floating point, going to nearest even, down, up, toward zero or in no named direction. [LASX rounding to whole floats: `lasx_xvfrint`, `lasx_xvfrintrne`, `lasx_xvfrintrm`, `lasx_xvfrintrp` and `lasx_xvfrintrz`](xvfrint-in-each-rounding-direction.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
