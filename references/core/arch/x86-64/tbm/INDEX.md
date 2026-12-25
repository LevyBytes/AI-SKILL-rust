# TBM intrinsics on `u64`

- Open when a range of bits is read with a compile-time start and length. [TBM: extracting a bit field with `_bextri_u64`](bextri-u64.md).
- Open when the first clear bit of a value is set, isolated or masked, or the bits below it are cleared. [TBM: the lowest zero bit with `_blcfill_u64`, `_blci_u64`, `_blcic_u64`, `_blcmsk_u64` and `_blcs_u64`](blc-lowest-zero-bit-u64.md).
- Open when all bits below the least significant one are filled, or it is isolated as a complement. [TBM: the lowest set bit with `_blsfill_u64` and `_blsic_u64`](blsfill-and-blsic-u64.md).
- Open when the run of equal bits at the low end of a value becomes a mask. [TBM: masks from trailing ones and zeros with `_t1mskc_u64` and `_tzmsk_u64`](t1mskc-and-tzmsk-u64.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
