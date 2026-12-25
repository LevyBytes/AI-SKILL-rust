# BMI2 intrinsics on `u64`

- Open when bits move between the low end of a value and the positions of a mask. [BMI2: scattering and gathering bits with `_pdep_u64` and `_pext_u64`](pdep-and-pext-u64.md).
- Open when only the lowest `index` bits of a value are kept. [BMI2: zeroing high bits with `_bzhi_u64`](bzhi-u64.md).
- Open when both halves of an unsigned product are needed and the flags must stay unchanged. [BMI2: full-width multiplication with `_mulx_u64`](mulx-u64.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
