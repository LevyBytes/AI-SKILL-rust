# AArch64 intrinsics

- Open when AArch64 code calls a NEON intrinsic that 32-bit Arm lacks: `f64` lanes, scalar forms such as `vqaddb_s8`, `_high` forms, reductions such as `vaddvq_u32`, tables such as `vqtbl1q_u8`, or plain `vld1q_u8`. [NEON intrinsics only AArch64 has](neon/INDEX.md).
- Open when Rust code uses Arm's Scalable Vector Extension through `svbool_t` and types such as `svfloat32_t`: predicates, loads, stores, arithmetic, comparisons or permutes. [SVE intrinsics](sve/INDEX.md).
- Open when Rust code with the `sve2` feature uses its additions to SVE: widening, narrowing, halving or predicated saturating arithmetic, non-temporal gathers and scatters, bitwise select, bit permutation or cryptography. [SVE2 intrinsics](sve2/INDEX.md).
- Open when a signature in `std::arch::aarch64` takes an `f64` NEON vector, a scalable SVE vector or tuple, `svpattern` or `svprfop`. [AArch64 vector types and SVE operand enums](types/INDEX.md).
- Open when code tags pointers and 16-byte memory granules, reads the tags back, or subtracts tagged pointers. [AArch64 memory tagging (MTE) intrinsics](mte/INDEX.md).
- Open when choosing what to use from `core::arch::aarch64`: platform-specific intrinsics for the `aarch64` platform. [`core::arch::aarch64` module](aarch64-module.md).
- Open when code needs a 64-bit random value from the processor, with or without reseeding, and must check for failure. [AArch64 `__rndr` and `__rndrrs`: hardware random numbers](rndr-and-rndrrs-hardware-random.md).
- Open when a cache line should be fetched into a chosen cache level before it is read or written. [AArch64 `_prefetch` with the `_PREFETCH_READ`, `_PREFETCH_WRITE` and `_PREFETCH_LOCALITY0` to `_PREFETCH_LOCALITY3` constants](prefetch-and-its-constants.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
