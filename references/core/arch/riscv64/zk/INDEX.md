# RV64 scalar AES and SHA-512 intrinsics

- Open when a final or middle round encrypts half of the state per call. [RV64 AES encryption rounds: `aes64es` and `aes64esm`](aes64es-and-aes64esm.md).
- Open when a final or middle round recovers half of the state per call. [RV64 AES decryption rounds: `aes64ds` and `aes64dsm`](aes64ds-and-aes64dsm.md).
- Open when round keys are derived for encryption, or converted for the equivalent inverse cipher. [RV64 AES key schedule: `aes64ks1i`, `aes64ks2` and `aes64im`](aes64ks1i-aes64ks2-and-aes64im.md).
- Open when Sigma0 or Sigma1 is computed on a 64-bit register. [RV64 SHA-512 Sigma functions: `sha512sig0` and `sha512sig1`](sha512sig0-and-sha512sig1.md).
- Open when Sum0 or Sum1 is computed on a 64-bit register. [RV64 SHA-512 Sum functions: `sha512sum0` and `sha512sum1`](sha512sum0-and-sha512sum1.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
