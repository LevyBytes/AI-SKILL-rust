# NEON: AES, SHA-1, SHA-256 and CRC32

- Open when a CRC32 checksum advances by 1, 2 or 4 bytes of data. [Arm `__crc32b`, `__crc32h` and `__crc32w`: CRC32 checksum steps](crc32b-crc32h-crc32w-checksum.md).
- Open when the CRC32-C variant of the checksum advances by 1, 2 or 4 bytes of data. [Arm `__crc32cb`, `__crc32ch` and `__crc32cw`: CRC32-C checksum steps](crc32cb-crc32ch-crc32cw-checksum.md).
- Open when AES blocks are encrypted or decrypted, one round and its mix-columns step at a time. [NEON `vaeseq_u8`, `vaesdq_u8`, `vaesmcq_u8` and `vaesimcq_u8`: AES rounds](vaeseq-vaesdq-vaesmcq-vaesimcq-aes-rounds.md).
- Open when a SHA-1 block is hashed with the choose, parity and majority rounds and its message schedule. [NEON `vsha1cq_u32`, `vsha1pq_u32`, `vsha1mq_u32`, `vsha1h_u32`, `vsha1su0q_u32` and `vsha1su1q_u32`: SHA-1](vsha1-hash-update-and-schedule.md).
- Open when a SHA-256 block goes through its hash updates and message schedule in hardware. [NEON `vsha256hq_u32`, `vsha256h2q_u32`, `vsha256su0q_u32` and `vsha256su1q_u32`: SHA-256](vsha256-hash-update-and-schedule.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
