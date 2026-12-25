# LoongArch64 intrinsics

- Open when an LSX or LASX signature uses `m128i`, `m128`, `m128d`, `m256i`, `m256`, `m256d` or an alias such as `v4f32`. [LoongArch64 vector types](types/INDEX.md).
- Open when LoongArch code works on 128-bit vectors through `lsx_*` functions, from integer and float arithmetic to shuffles, comparisons and loads. [LSX intrinsics](lsx/INDEX.md).
- Open when LoongArch code works on 256-bit vectors through `lasx_*` functions, from integer and float arithmetic to shuffles, comparisons and loads. [LASX intrinsics](lasx/INDEX.md).
- Open when 64-bit LoongArch code needs the import path, target `cfg` and nightly feature of its intrinsics. [`core::arch::loongarch64` module](loongarch64-module.md).
- Open when a kernel maintains caches, walks a page table in its refill handler or checks an address against a limit. [LoongArch64 memory management: `cacop`, `lddir`, `ldpte`, `asrtle` and `asrtgt`](cache-page-table-and-address-checks.md).
- Open when privileged code reads or swaps a control and status register, or a 64-bit IO register or counter is read. [LoongArch64 registers: `csrrd`, `csrwr`, `csrxchg`, `iocsrrd_d`, `iocsrwr_d` and `rdtime_d`](control-registers-and-stable-counter-of-64-bits.md).
- Open when computing an IEEE 802.3 or a Castagnoli CRC with processor instructions. [LoongArch64 checksums: the `crc_w` and `crcc_w` functions for bytes, halfwords, words and doublewords](crc-and-crcc-checksums.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
