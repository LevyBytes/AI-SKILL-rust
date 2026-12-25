# RISC-V scalar SHA-256, SM3 and SM4 intrinsics

- Open when a SHA-224 or SHA-256 implementation computes its Sigma0 or Sigma1 transformation. [RISC-V SHA-256 Sigma functions: `sha256sig0` and `sha256sig1`](sha256sig0-and-sha256sig1.md).
- Open when a SHA-224 or SHA-256 implementation computes its Sum0 or Sum1 transformation. [RISC-V SHA-256 Sum functions: `sha256sum0` and `sha256sum1`](sha256sum0-and-sha256sum1.md).
- Open when the P0 or P1 transformation is needed in the compression function or message expansion. [RISC-V SM3 hash permutations: `sm3p0` and `sm3p1`](sm3p0-and-sm3p1.md).
- Open when data blocks are encrypted or decrypted and the round function must be built from four byte steps. [RISC-V SM4 block cipher round: `sm4ed`](sm4ed-encrypt-and-decrypt.md).
- Open when round keys are derived from the cipher key, four byte steps for each. [RISC-V SM4 key schedule: `sm4ks`](sm4ks-key-schedule.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
