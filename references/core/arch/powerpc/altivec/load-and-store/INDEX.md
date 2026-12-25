# AltiVec loads and stores

- Open when a whole vector is read at a pointer plus an offset, optionally marked least recently used. [AltiVec indexed load: `vec_ld` and `vec_ldl`](vec-ld-and-vec-ldl.md).
- Open when 16 bytes are written to an address whose low four bits are ignored, optionally marking the cache line as soon to be replaced. [AltiVec aligned store: `vec_st` and `vec_stl`](vec-st-and-vec-stl.md).
- Open when a single byte, halfword or word moves between memory and the lane that its address selects. [AltiVec load and store of one element: `vec_lde` and `vec_ste`](vec-lde-and-vec-ste.md).
- Open when a vector is read or written at an address that need not be a multiple of 16. [VSX unaligned load and store: `vec_xl` and `vec_xst`](vec-xl-and-vec-xst.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
