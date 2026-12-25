# Armv6 SIMD32 intrinsics

- Open when packed signed values are added and a later `__sel` depends on the result of each lane. [Armv6 SIMD32 `__sadd8` and `__sadd16`: packed addition that sets the GE flags](sadd8-and-sadd16-add-setting-ge.md).
- Open when packed signed bytes or halfwords must be added and clamped at their limits. [Armv6 SIMD32 `__qadd8` and `__qadd16`: saturating packed addition](qadd8-and-qadd16-saturating-add.md).
- Open when half of the sum of packed signed bytes or halfwords is wanted. [Armv6 SIMD32 `__shadd8` and `__shadd16`: halving packed addition](shadd8-and-shadd16-halving-add.md).
- Open when packed signed or unsigned bytes are subtracted and the GE flags are read afterwards, for example by `__sel`. [Armv6 SIMD32 `__ssub8` and `__usub8`: byte subtraction that sets the GE flags](ssub8-and-usub8-subtract-setting-ge.md).
- Open when packed signed bytes or halfwords must be subtracted and clamped at their limits. [Armv6 SIMD32 `__qsub8` and `__qsub16`: saturating packed subtraction](qsub8-and-qsub16-saturating-subtract.md).
- Open when half of the difference of packed signed bytes or halfwords is wanted. [Armv6 SIMD32 `__shsub8` and `__shsub16`: halving packed subtraction](shsub8-and-shsub16-halving-subtract.md).
- Open when the two halfword lanes need opposite operations on exchanged halves of the second operand, with or without saturation. [Armv6 SIMD32 `__qasx`, `__qsax` and `__sasx`: adding one halfword and subtracting the other](qasx-qsax-sasx-exchange-add-subtract.md).
- Open when each result byte should come from one of two operands depending on an earlier packed comparison. [Armv6 SIMD32 `__sel`: choosing bytes by the GE flags](sel-select-bytes-by-ge.md).
- Open when a dot product of two halfword pairs is needed, straight or crosswise. [Armv6 SIMD32 `__smuad` and `__smuadx`: two halfword products added](smuad-and-smuadx-dual-multiply-add.md).
- Open when the difference of two halfword products is needed, straight or crosswise. [Armv6 SIMD32 `__smusd` and `__smusdx`: two halfword products subtracted](smusd-and-smusdx-dual-multiply-subtract.md).
- Open when the sum or difference of two halfword products must be added to a 32-bit total. [Armv6 SIMD32 `__smlad` and `__smlsd`: dual multiply with accumulation](smlad-and-smlsd-dual-multiply-accumulate.md).
- Open when four pairs of bytes are compared by the total of their distances, alone or added to a running value. [Armv6 SIMD32 `__usad8` and `__usada8`: sum of absolute byte differences](usad8-and-usada8-absolute-differences.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
