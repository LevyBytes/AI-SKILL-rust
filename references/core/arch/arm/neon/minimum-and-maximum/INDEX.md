# NEON: minimum and maximum

- Open when the larger of two `f16`, `f32` or signed lanes is wanted, or such lanes need a lower bound. [NEON `vmax` and `vmaxq` for floats and signed integers: maximum](vmax-floats-signed.md).
- Open when the larger of two `u8`, `u16` or `u32` lanes is wanted, or such lanes need a lower bound. [NEON `vmax` and `vmaxq` for unsigned integers: maximum](vmax-unsigned.md).
- Open when the smaller of two `f16`, `f32` or signed lanes is wanted, or such lanes need an upper bound. [NEON `vmin` and `vminq` for floats and signed integers: minimum](vmin-floats-signed.md).
- Open when the smaller of two `u8`, `u16` or `u32` lanes is wanted, or such lanes need an upper bound. [NEON `vmin` and `vminq` for unsigned integers: minimum](vmin-unsigned.md).
- Open when the larger of two float lanes is wanted through the maximum-number operation instead of `vmax`. [NEON `vmaxnm` and `vmaxnmq`: float maximum number](vmaxnm-maximum-number.md).
- Open when the smaller of two float lanes is wanted through the minimum-number operation instead of `vmin`. [NEON `vminnm` and `vminnmq`: float minimum number](vminnm-minimum-number.md).
- Open when neighbouring lanes of two D registers are folded to the larger value. [NEON `vpmax`: folding maximum of adjacent lanes](vpmax-pairwise-maximum.md).
- Open when neighbouring lanes of two D registers are folded to the smaller value. [NEON `vpmin`: folding minimum of adjacent lanes](vpmin-pairwise-minimum.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
