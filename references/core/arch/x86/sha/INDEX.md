# SHA, SM3 and SM4 intrinsics

- Open when implementing this hash four rounds at a time, with state variable E and the next four message values. [SHA-1 with `_mm_sha1rnds4_epu32`, `_mm_sha1nexte_epu32`, `_mm_sha1msg1_epu32` and `_mm_sha1msg2_epu32`](sha1-rounds-and-message-schedule.md).
- Open when implementing this hash two rounds at a time and preparing the next four message values. [SHA-256 with `_mm_sha256rnds2_epu32`, `_mm_sha256msg1_epu32` and `_mm_sha256msg2_epu32`](sha256-rounds-and-message-schedule.md).
- Open when implementing this hash two rounds at a time and scheduling its 64-bit message words. [SHA-512 with `_mm256_sha512rnds2_epi64`, `_mm256_sha512msg1_epi64` and `_mm256_sha512msg2_epi64`](sha512-rounds-and-message-schedule.md).
- Open when implementing this hash two rounds at a time and scheduling its message. [SM3 hash with `_mm_sm3rnds2_epi32`, `_mm_sm3msg1_epi32` and `_mm_sm3msg2_epi32`](sm3-rounds-and-message-schedule.md).
- Open when implementing this cipher four rounds at a time on independent 128-bit lanes. [SM4 cipher with `_mm_sm4rnds4_epi32`, `_mm256_sm4rnds4_epi32`, `_mm_sm4key4_epi32` and `_mm256_sm4key4_epi32`](sm4-rounds-and-key-expansion.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
