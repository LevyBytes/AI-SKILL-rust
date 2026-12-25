# PowerPC intrinsics that only the 64-bit target has

- Open when 64-bit PowerPC code needs the import path, target `cfg` and nightly feature of its intrinsics. [`core::arch::powerpc64` module](powerpc64-module.md).
- Open when the tail of a buffer is shorter than 16 bytes and the rest of the vector should be zero. [PowerPC64 load of a given number of bytes: `vec_xl_len`](vec-xl-len-partial-load.md).
- Open when only the first bytes of a vector may be written, as at the end of a buffer. [PowerPC64 store of a given number of bytes: `vec_xst_len`](vec-xst-len-partial-store.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
