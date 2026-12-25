# SSE4.2 intrinsics

- Open when choosing `IMM8` for null-terminated strings: data size, comparison, polarity and which index is returned. [`_mm_cmpistri`: index of a match in strings with implicit lengths, and its control modes](cmpistri-and-its-control-modes.md).
- Open when a 16-byte block is searched with `_SIDD_CMP_EQUAL_ORDERED` or `_SIDD_CMP_EQUAL_ANY`. [`_mm_cmpistri`: Examples of finding a substring or any of a set of characters](cmpistri-examples-substring-and-character-set.md).
- Open when finding the first byte inside ranges such as `[A-Za-z0-9]`, or comparing UTF-16 strings. [`_mm_cmpistri`: Examples of searching for a character range and in 16-bit text](cmpistri-examples-character-ranges-and-utf16.md).
- Open when string lengths are passed as arguments, for example to search for only the first characters of a vector. [`_mm_cmpestri`: index of a match in strings with explicit lengths, its control modes and an example](cmpestri-its-control-modes-and-example.md).
- Open when every matching position is needed instead of the first index. [SSE4.2: string compares that return a mask vector, `_mm_cmpistrm` and `_mm_cmpestrm`](cmpistrm-and-cmpestrm.md).
- Open when a loop over null-terminated text must know whether the mask was non-zero or a string held a null character. [SSE4.2: flags for implicit-length string compares, `_mm_cmpistrz`, `_mm_cmpistrc`, `_mm_cmpistrs`, `_mm_cmpistro` and `_mm_cmpistra`](cmpistr-flags-z-c-s-o-and-a.md).
- Open when a loop over text with given lengths must know whether the mask was non-zero or a string held a null character. [SSE4.2: flags for explicit-length string compares, `_mm_cmpestrz`, `_mm_cmpestrc`, `_mm_cmpestrs`, `_mm_cmpestro` and `_mm_cmpestra`](cmpestr-flags-z-c-s-o-and-a.md).
- Open when a checksum is accumulated over 1, 2 or 4 bytes at a time. [SSE4.2: CRC32-C with `_mm_crc32_u8`, `_mm_crc32_u16` and `_mm_crc32_u32`](crc32-u8-to-u32.md).
- Open when marking `i64` lanes of `a` that exceed those of `b`. [SSE4.2: 64-bit integer greater-than with `_mm_cmpgt_epi64`](cmpgt-epi64.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
