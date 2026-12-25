# AES intrinsics

- Open when an `__m128i` block is encrypted step by step with prepared round keys. [AES: encryption rounds `_mm_aesenc_si128` and `_mm_aesenclast_si128`](aesenc-and-aesenclast.md).
- Open when an `__m128i` block is turned back into plaintext with prepared round keys. [AES: decryption rounds `_mm_aesdec_si128` and `_mm_aesdeclast_si128`](aesdec-and-aesdeclast.md).
- Open when a cipher key is expanded into round keys, or `InvMixColumns` is applied to a vector. [AES: preparing round keys with `_mm_aeskeygenassist_si128` and `_mm_aesimc_si128`](aeskeygenassist-and-aesimc.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
