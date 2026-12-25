# AArch64 NEON: SHA-512, SHA-3, SM3, SM4 and CRC32 of 64 bits

- Open when a SHA-512 block goes through its hash updates and message schedule in hardware. [AArch64 NEON `vsha512hq_u64`, `vsha512h2q_u64`, `vsha512su0q_u64` and `vsha512su1q_u64`: SHA-512](vsha512-hash-update-and-schedule.md).
- Open when code built for the `sha3` target feature combines a bit clear or a rotation with an exclusive OR in one instruction. [AArch64 NEON `vbcaxq` and `vxarq_u64`: bit clear and exclusive OR, exclusive OR and rotate](vbcaxq-and-vxarq-sha3-logic.md).
- Open when code built for the `sha3` target feature combines three vectors, or a rotation and an exclusive OR, in one instruction. [AArch64 NEON `veor3q` and `vrax1q_u64`: three-way exclusive OR, rotate and exclusive OR](veor3q-and-vrax1q-sha3-xor.md).
- Open when an SM3 hash implementation needs the PARTW1 or PARTW2 instruction. [AArch64 NEON `vsm3partw1q_u32` and `vsm3partw2q_u32`: SM3 PARTW steps](vsm3partw1q-and-vsm3partw2q-schedule.md).
- Open when an SM3 hash implementation needs the SS1, TT1 or TT2 instructions. [AArch64 NEON `vsm3ss1q_u32`, `vsm3tt1aq_u32`, `vsm3tt1bq_u32`, `vsm3tt2aq_u32` and `vsm3tt2bq_u32`: SM3 SS and TT steps](vsm3ss1q-and-vsm3tt-compression.md).
- Open when blocks are encrypted with SM4 or its round keys are derived. [AArch64 NEON `vsm4eq_u32` and `vsm4ekeyq_u32`: SM4 encryption and key schedule](vsm4eq-and-vsm4ekeyq-cipher.md).
- Open when a CRC32 or CRC32-C checksum should advance by eight bytes at a time. [AArch64 `__crc32d` and `__crc32cd`: CRC32 of 64 bits](crc32d-and-crc32cd-checksum.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
