# BMI1 intrinsics on `u32`

- Open when a range of bits is read by start and length, given separately or packed in one control word. [BMI1: extracting a bit field with `_bextr_u32` and `_bextr2_u32`](bextr-and-bextr2-u32.md).
- Open when bits listed in one mask must be cleared from another value. [BMI1: AND with an inverted operand, `_andn_u32`](andn-u32.md).
- Open when looping over set bits by isolating, masking up to, or clearing the lowest one. [BMI1: the lowest set bit with `_blsi_u32`, `_blsmsk_u32` and `_blsr_u32`](blsi-blsmsk-and-blsr-u32.md).
- Open when finding the index of the first set bit, or the result for an input of zero. [BMI1: counting trailing zeros with `_tzcnt_u16`, `_tzcnt_u32` and `_mm_tzcnt_32`](tzcnt-u16-and-u32.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
