# AMX tile intrinsics

- Open when Rust code lets the compiler allocate AMX tiles and must set their shape before the first call. [`__tile1024i`: a tile register with its rows and column bytes](tile1024i.md).
- Open when setting the palette, rows and bytes per row of all tiles in a 64-byte block, or returning tiles to the init state. [AMX: tile configuration with `_tile_loadconfig`, `_tile_storeconfig` and `_tile_release`](tile-loadconfig-storeconfig-and-release.md).
- Open when matrix rows are read by base address and stride, with or without a hint that they are not reused soon. [AMX: loading a tile with `_tile_loadd`, `__tile_loadd`, `_tile_stream_loadd` and `__tile_stream_loadd`](tile-loadd-and-tile-stream-loadd.md).
- Open when several processors are likely to read the same matrix rows. [AMX: loading read-shared rows with `_tile_loaddrs`, `__tile_loaddrs`, `_tile_stream_loaddrs` and `__tile_stream_loaddrs`](tile-loaddrs-and-tile-stream-loaddrs.md).
- Open when result rows are written to memory by base address and stride. [AMX: storing a tile with `_tile_stored` and `__tile_stored`](tile-stored.md).
- Open when an accumulator tile starts at zero. [AMX: clearing a tile with `_tile_zero` and `__tile_zero`](tile-zero.md).
- Open when `i8` rows are multiplied by `i8` or `u8` columns and accumulated in 32 bits. [AMX: byte dot products with signed `a`, `_tile_dpbssd`, `__tile_dpbssd`, `_tile_dpbsud` and `__tile_dpbsud`](tile-dpbssd-and-tile-dpbsud.md).
- Open when `u8` rows are multiplied by `i8` or `u8` columns and accumulated in 32 bits. [AMX: byte dot products with unsigned `a`, `_tile_dpbusd`, `__tile_dpbusd`, `_tile_dpbuud` and `__tile_dpbuud`](tile-dpbusd-and-tile-dpbuud.md).
- Open when BF16 or half-precision matrices are multiplied into single-precision sums. [AMX: 16-bit float dot products with `_tile_dpbf16ps`, `__tile_dpbf16ps`, `_tile_dpfp16ps` and `__tile_dpfp16ps`](tile-dpbf16ps-and-tile-dpfp16ps.md).
- Open when matrices of E5M2 or E4M3 values, or a mix of both, are multiplied into single-precision sums. [AMX: 8-bit float dot products with `_tile_dpbf8ps`, `_tile_dpbhf8ps`, `_tile_dphbf8ps` and `_tile_dphf8ps`](tile-dp-with-bf8-and-hf8.md).
- Open when tiles hold half-precision real and imaginary pairs and either part of the product is needed. [AMX: complex matrix multiplication with `_tile_cmmimfp16ps` and `_tile_cmmrlfp16ps`](tile-cmmimfp16ps-and-tile-cmmrlfp16ps.md).
- Open when a row continues in a `__m512i` unchanged, chosen by a variable or an immediate. [AMX: copying one tile row into a vector with `_tile_movrow`, `__tile_movrow` and `_tile_movrowi`](tile-movrow-and-tile-movrowi.md).
- Open when 32-bit integer sums leave a tile as single-precision values. [AMX: a tile row of `i32` to `f32` with `_tile_cvtrowd2ps`, `__tile_cvtrowd2ps` and `_tile_cvtrowd2psi`](tile-cvtrowd2ps-and-tile-cvtrowd2psi.md).
- Open when results leave a tile as 16-bit floats in the high or low half of each 32-bit lane. [AMX: a tile row of `f32` to half precision with `_tile_cvtrowps2phh`, `_tile_cvtrowps2phhi`, `_tile_cvtrowps2phl` and `_tile_cvtrowps2phli`](tile-cvtrowps2phh-and-tile-cvtrowps2phl.md).
- Open when results leave a tile as bfloat16 in the high or low half of each 32-bit lane. [AMX: a tile row of `f32` to BF16 with `_tile_cvtrowps2bf16h`, `_tile_cvtrowps2bf16hi`, `_tile_cvtrowps2bf16l` and `_tile_cvtrowps2bf16li`](tile-cvtrowps2bf16h-and-tile-cvtrowps2bf16l.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
