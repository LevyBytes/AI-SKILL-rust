# SVE: conversions, extension and rounding

- Open when SVE code changes the precision of floating-point lanes. [SVE: converting between `f32` and `f64` with `svcvt`](svcvt-f32-f64.md).
- Open when SVE code turns `s32` or `s64` lanes into `f32` or `f64`, of equal or other width. [SVE: converting signed integers to floats with `svcvt`](svcvt-signed-to-floats.md).
- Open when SVE code turns `u32` or `u64` lanes into `f32` or `f64`, of equal or other width. [SVE: converting unsigned integers to floats with `svcvt`](svcvt-unsigned-to-floats.md).
- Open when SVE code turns `f32` or `f64` lanes into `s32` or `s64`, of equal or other width. [SVE: converting floats to signed integers with `svcvt`](svcvt-floats-to-signed.md).
- Open when SVE code turns `f32` or `f64` lanes into `u32` or `u64`, of equal or other width. [SVE: converting floats to unsigned integers with `svcvt`](svcvt-floats-to-unsigned.md).
- Open when SVE code sign-extends or zero-extends the lowest byte of each lane in place, for `s16` to `s64` elements. [SVE: extending the low 8 bits with `svextb` on `s16` to `s64`](svextb-s16-s32-s64.md).
- Open when SVE code sign-extends or zero-extends the lowest byte of each lane in place, for `u16` to `u64` elements. [SVE: extending the low 8 bits with `svextb` on `u16` to `u64`](svextb-u16-u32-u64.md).
- Open when SVE code sign-extends or zero-extends the lowest halfword of 32 or 64-bit lanes in place. [SVE: extending the low 16 bits with `svexth`](svexth.md).
- Open when SVE code sign-extends or zero-extends the lowest word of 64-bit lanes in place. [SVE: extending the low 32 bits with `svextw`](svextw.md).
- Open when SVE code rounds floats to the closest integral value and must decide where halves go, to even or away from zero. [SVE: rounding to nearest with `svrintn` and `svrinta`](svrintn-svrinta.md).
- Open when SVE code needs the floor or ceiling of `f32` or `f64` lanes. [SVE: rounding down and up with `svrintm` and `svrintp`](svrintm-svrintp.md).
- Open when SVE code drops the fraction of `f32` or `f64` lanes and keeps them as floats. [SVE: rounding toward zero with `svrintz`](svrintz.md).
- Open when SVE code follows the rounding mode in force, in the inexact or exact variant. [SVE: rounding in the current mode with `svrinti` and `svrintx`](svrinti-svrintx.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
