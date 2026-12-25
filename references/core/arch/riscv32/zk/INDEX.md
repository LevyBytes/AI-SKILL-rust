# RV32 scalar AES and SHA-512 intrinsics

- Open when a final or middle round encrypts one state byte at a time. [RV32 AES encryption rounds: `aes32esi` and `aes32esmi`](aes32esi-and-aes32esmi.md).
- Open when a final or middle round recovers plaintext one state byte at a time. [RV32 AES decryption rounds: `aes32dsi` and `aes32dsmi`](aes32dsi-and-aes32dsmi.md).
- Open when the first Sigma transformation is computed on a 64-bit value held in two 32-bit registers. [RV32 SHA-512 Sigma0 in two halves: `sha512sig0h` and `sha512sig0l`](sha512sig0h-and-sha512sig0l.md).
- Open when the second Sigma transformation is computed on a 64-bit value held in two 32-bit registers. [RV32 SHA-512 Sigma1 in two halves: `sha512sig1h` and `sha512sig1l`](sha512sig1h-and-sha512sig1l.md).
- Open when Sum0 or Sum1 is computed on a 64-bit value held in two 32-bit registers. [RV32 SHA-512 Sum functions: `sha512sum0r` and `sha512sum1r`](sha512sum0r-and-sha512sum1r.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
