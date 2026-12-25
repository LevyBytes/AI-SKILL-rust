# AArch64 NEON: bit reinterpretation with `f64` and `p64`

- Open when the bits of a 64-bit vector of any other lane type should be used as a double. [AArch64 NEON `vreinterpret_f64`: reading a D register as `f64`](vreinterpret-to-f64.md).
- Open when the bits of a 128-bit vector of any other lane type should be used as two doubles. [AArch64 NEON `vreinterpretq_f64`: reading a Q register as `f64` lanes](vreinterpretq-to-f64.md).
- Open when the bits of doubles or 64-bit polynomials should be used as 64-bit integers, or doubles as `f16` lanes. [AArch64 NEON `vreinterpret` from `f64` to `f16`, `s64` and `u64`, and from `p64` to `s64` and `u64`: bit casts](vreinterpret-f64-to-f16-s64-u64.md).
- Open when 64-bit integers, doubles or `f32` lanes should be used as 64-bit polynomials, or doubles as `f32` or signed bytes. [AArch64 NEON `vreinterpret` to `p64`, from `f64` and `p64` to `f32`, and from `f64` to `s8`: bit casts](vreinterpret-to-p64-f32-and-s8.md).
- Open when the bits of doubles should be used as bytes, halfwords, words or one 128-bit polynomial. [AArch64 NEON `vreinterpret` from `f64` to `s16`, `s32`, `u8`, `u16`, `u32`, `p8`, `p16` and `p128`: bit casts](vreinterpret-f64-to-small-integers.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
