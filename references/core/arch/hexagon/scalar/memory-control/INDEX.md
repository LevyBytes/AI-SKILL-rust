# Hexagon scalar: cache, prefetch, DMA and TLB instructions

- Open when the cache line at an address must be written back, discarded, or both. [Hexagon scalar: cleaning and invalidating the data cache with `Q6_dccleana_A`, `Q6_dccleaninva_A` and `Q6_dcinva_A`](dccleana-dccleaninva-and-dcinva.md).
- Open when a cache line should be set to zero by its address instead of by stores. [Hexagon scalar: zeroing a data cache address with `Q6_dczeroa_A`](dczeroa.md).
- Open when data should be fetched into the data cache by address, or into L2 with a 32- or 64-bit control operand. [Hexagon scalar: prefetching with `Q6_dcfetch_A`, `Q6_l2fetch_AR` and `Q6_l2fetch_AP`](dcfetch-and-l2fetch.md).
- Open when code starts a transfer at an address, links a second address to a first, or resumes, on V68 or later. [Hexagon scalar: starting DMA with `Q6_dmstart_A`, `Q6_dmlink_AA` and `Q6_dmresume_A`](dmstart-dmlink-and-dmresume.md).
- Open when code needs the state of a transfer as an `i32`, or must wait for it or halt it, on V68 or later. [Hexagon scalar: polling, awaiting and pausing DMA with `dmpoll`, `dmwait` and `dmpause`](dmpoll-dmwait-and-dmpause.md).
- Open when a translation entry in a register pair is matched against a register, with the answer in a predicate. [Hexagon scalar: testing a TLB entry with `tlbmatch`](tlbmatch.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
