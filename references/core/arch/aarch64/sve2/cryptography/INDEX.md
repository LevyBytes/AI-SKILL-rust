# SVE2: AES, SM4 and SHA-3 instructions

- Open when SVE2 code mixes 64-bit lanes in SHA-3 code with the `sve2-sha3` feature. [SVE2: rotate left by one and exclusive OR with `svrax1`](svrax1.md).
- Open when SVE2 code encrypts or decrypts blocks with round keys and the mix columns step, with the `sve2-aes` feature. [SVE2: AES rounds with `svaese`, `svaesmc`, `svaesd` and `svaesimc`](svaese-svaesmc-svaesd-svaesimc.md).
- Open when SVE2 code encrypts SM4 blocks or derives their round keys with the `sve2-sm4` feature. [SVE2: SM4 encryption and key expansion with `svsm4e` and `svsm4ekey`](svsm4e-svsm4ekey.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
