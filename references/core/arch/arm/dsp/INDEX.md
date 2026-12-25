# Arm DSP intrinsics

- Open when two signed halfwords, bottom or top of each register, must be multiplied to a full `i32`. [Arm DSP `__smulbb`, `__smulbt`, `__smultb` and `__smultt`: 16-bit by 16-bit products](smulbb-smulbt-smultb-smultt-halfword-products.md).
- Open when a word is scaled by a signed halfword and only the upper 32 bits of the 48-bit product matter. [Arm DSP `__smulwb` and `__smulwt`: 32-bit by 16-bit products](smulwb-and-smulwt-word-by-halfword.md).
- Open when the product of two signed halfwords must be added to a 32-bit accumulator. [Arm DSP `__smlabb`, `__smlabt`, `__smlatb` and `__smlatt`: halfword multiply-accumulate](smlabb-smlabt-smlatb-smlatt-accumulate.md).
- Open when the upper part of a 32-bit by 16-bit product must be added to an accumulator. [Arm DSP `__smlawb` and `__smlawt`: word by halfword multiply-accumulate](smlawb-and-smlawt-accumulate.md).
- Open when signed 32-bit addition, subtraction or doubling must clamp instead of wrapping and record it in the Q flag. [Arm DSP `__qadd`, `__qsub` and `__qdbl`: saturating 32-bit arithmetic](qadd-qsub-qdbl-saturating.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
