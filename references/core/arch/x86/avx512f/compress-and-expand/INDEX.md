# AVX-512F: packing and spreading the lanes a mask selects

- Open when filtering `i32` lanes by mask so the kept ones become contiguous in a register or in memory. [AVX-512F: packing selected 32-bit integers together with `compress_epi32` and `compressstoreu_epi32`](compress-epi32-and-compressstoreu-epi32.md).
- Open when filtering `i64` lanes by mask so the kept ones become contiguous in a register or in memory. [AVX-512F: packing selected 64-bit integers together with `compress_epi64` and `compressstoreu_epi64`](compress-epi64-and-compressstoreu-epi64.md).
- Open when filtering `f32` lanes by mask so the kept ones become contiguous in a register or in memory. [AVX-512F: packing selected single-precision floats together with `compress_ps` and `compressstoreu_ps`](compress-ps-and-compressstoreu-ps.md).
- Open when filtering `f64` lanes by mask so the kept ones become contiguous in a register or in memory. [AVX-512F: packing selected double-precision floats together with `compress_pd` and `compressstoreu_pd`](compress-pd-and-compressstoreu-pd.md).
- Open when the low `i32` lanes of a register must go, in order, to the positions a mask sets. [AVX-512F: spreading contiguous 32-bit integers into selected lanes with `expand_epi32`](expand-epi32.md).
- Open when the low `i64` lanes of a register must go, in order, to the positions a mask sets. [AVX-512F: spreading contiguous 64-bit integers into selected lanes with `expand_epi64`](expand-epi64.md).
- Open when the low `f32` lanes of a register must go, in order, to the positions a mask sets. [AVX-512F: spreading contiguous single-precision floats into selected lanes with `expand_ps`](expand-ps.md).
- Open when the low `f64` lanes of a register must go, in order, to the positions a mask sets. [AVX-512F: spreading contiguous double-precision floats into selected lanes with `expand_pd`](expand-pd.md).
- Open when consecutive `i32` values in unaligned memory must go, in order, to the positions a mask sets. [AVX-512F: loading contiguous 32-bit integers into selected lanes with `expandloadu_epi32`](expandloadu-epi32.md).
- Open when consecutive `i64` values in unaligned memory must go, in order, to the positions a mask sets. [AVX-512F: loading contiguous 64-bit integers into selected lanes with `expandloadu_epi64`](expandloadu-epi64.md).
- Open when consecutive `f32` values in unaligned memory must go, in order, to the positions a mask sets. [AVX-512F: loading contiguous single-precision floats into selected lanes with `expandloadu_ps`](expandloadu-ps.md).
- Open when consecutive `f64` values in unaligned memory must go, in order, to the positions a mask sets. [AVX-512F: loading contiguous double-precision floats into selected lanes with `expandloadu_pd`](expandloadu-pd.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
