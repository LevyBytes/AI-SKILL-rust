# Key Locker intrinsics

- Open when the key that wraps all handles is set, with its `control` bits and what the CPU must support. [Key Locker: loading the internal wrapping key with `_mm_loadiwkey`](loadiwkey.md).
- Open when a raw key is exchanged for a handle, or when its usage restrictions and layout matter. [Key Locker: wrapping an AES key into a handle with `_mm_encodekey128_u32` and `_mm_encodekey256_u32`](encodekey128-and-encodekey256.md).
- Open when a single 16-byte block is encrypted or decrypted through a key handle. [Key Locker: one block with `_mm_aesenc128kl_u8`, `_mm_aesdec128kl_u8`, `_mm_aesenc256kl_u8` and `_mm_aesdec256kl_u8`](aesenc-and-aesdec-with-128kl-and-256kl.md).
- Open when bulk data is encrypted or decrypted through a key handle, eight blocks per call. [Key Locker: eight blocks with `_mm_aesencwide128kl_u8`, `_mm_aesdecwide128kl_u8`, `_mm_aesencwide256kl_u8` and `_mm_aesdecwide256kl_u8`](aesencwide-and-aesdecwide-128kl-and-256kl.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
