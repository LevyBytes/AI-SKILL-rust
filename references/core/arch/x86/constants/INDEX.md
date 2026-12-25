# x86 and x86-64 constants

- Open when the value of a flag for invalid, denormal, zero-divide, overflow, underflow or inexact results is needed. [MXCSR constants for exceptions: `_MM_EXCEPT_*` flags and `_MM_MASK_*` masks](mm-except-and-mm-mask-exception-constants.md).
- Open when the value passed to `_MM_SET_ROUNDING_MODE` or `_MM_SET_FLUSH_ZERO_MODE` is needed. [MXCSR constants for modes: `_MM_ROUND_*` and `_MM_FLUSH_ZERO_*`](mm-round-and-mm-flush-zero-constants.md).
- Open when an intrinsic takes a `ROUNDING` or `SAE` argument: nearest, down, up, truncate or `MXCSR.RC`, with exceptions raised or suppressed. [`_MM_FROUND_*` rounding controls](mm-fround-rounding-control.md).
- Open when building the `IMM8` of `_mm_cmpistri` or `_mm_cmpestri` from data size, comparison, polarity and result flags. [`_SIDD_*` string compare controls](sidd-string-compare-control.md).
- Open when choosing among ordered or unordered, signaling or non-signaling forms of equal, less-than and their negations. [Float compare predicates `0x00` to `0x13`: `_CMP_EQ_OQ` to `_CMP_UNORD_S`](cmp-eq-oq-to-cmp-unord-s.md).
- Open when a comparison needs signaling not-equal, non-signaling negated forms, `_CMP_GE_OQ` or `_CMP_GT_OQ`. [Float compare predicates `0x14` to `0x1f`: `_CMP_NEQ_US` to `_CMP_TRUE_US`](cmp-neq-us-to-cmp-true-us.md).
- Open when a compare intrinsic takes an `_MM_CMPINT_ENUM` such as equal, less-than or not-equal. [`_MM_CMPINT_*` integer compare predicates](mm-cmpint-integer-compare-predicates.md).
- Open when a `getmant` intrinsic needs the range of the mantissa and the treatment of its sign. [`_MM_MANT_NORM_*` intervals and `_MM_MANT_SIGN_*` sign controls](mm-mant-norm-and-mm-mant-sign.md).
- Open when code names an `_MM_PERM_ENUM` value such as `_MM_PERM_AACD`, or its number is needed. [`_MM_PERM_AAAA` to `_MM_PERM_ABDD`: shuffle controls that start with `AA` or `AB`](mm-perm-aaaa-to-abdd.md).
- Open when code names an `_MM_PERM_ENUM` value such as `_MM_PERM_ACCD`, or its number is needed. [`_MM_PERM_ACAA` to `_MM_PERM_ADDD`: shuffle controls that start with `AC` or `AD`](mm-perm-acaa-to-addd.md).
- Open when code names an `_MM_PERM_ENUM` value such as `_MM_PERM_BACD`, or its number is needed. [`_MM_PERM_BAAA` to `_MM_PERM_BBDD`: shuffle controls that start with `BA` or `BB`](mm-perm-baaa-to-bbdd.md).
- Open when code names an `_MM_PERM_ENUM` value such as `_MM_PERM_BCCD`, or its number is needed. [`_MM_PERM_BCAA` to `_MM_PERM_BDDD`: shuffle controls that start with `BC` or `BD`](mm-perm-bcaa-to-bddd.md).
- Open when code names an `_MM_PERM_ENUM` value such as `_MM_PERM_CACD`, or its number is needed. [`_MM_PERM_CAAA` to `_MM_PERM_CBDD`: shuffle controls that start with `CA` or `CB`](mm-perm-caaa-to-cbdd.md).
- Open when code names an `_MM_PERM_ENUM` value such as `_MM_PERM_CCCD`, or its number is needed. [`_MM_PERM_CCAA` to `_MM_PERM_CDDD`: shuffle controls that start with `CC` or `CD`](mm-perm-ccaa-to-cddd.md).
- Open when code names an `_MM_PERM_ENUM` value such as `_MM_PERM_DACD`, or its number is needed. [`_MM_PERM_DAAA` to `_MM_PERM_DBDD`: shuffle controls that start with `DA` or `DB`](mm-perm-daaa-to-dbdd.md).
- Open when code names an `_MM_PERM_ENUM` value such as `_MM_PERM_DCCD`, or its number is needed. [`_MM_PERM_DCAA` to `_MM_PERM_DDDD`: shuffle controls that start with `DC` or `DD`](mm-perm-dcaa-to-dddd.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
