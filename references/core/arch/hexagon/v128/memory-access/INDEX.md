# HVX 128-byte vector: gather, scatter and predicated stores

- Open when halfwords or words are loaded from a region at the offset each lane holds and written to a vector address. [HVX 128-byte vector: gathering with `Q6_vgather_ARMVh`, `Q6_vgather_ARMVw` and `Q6_vgather_ARMWw`](vgather.md).
- Open when only the lanes a mask marks should be loaded from their offsets. [HVX 128-byte vector: predicated gathering with `Q6_vgather_AQRMVh`, `Q6_vgather_AQRMVw` and `Q6_vgather_AQRMWw`](vgather-with-predicate.md).
- Open when storing halfword or word lanes at individual offsets, or adding them to what memory holds there. [HVX 128-byte vector: scattering with `Q6_vscatter_RMVhV`, `Q6_vscatteracc_RMVhV` and their word forms](vscatter-and-vscatteracc.md).
- Open when only the lanes a mask marks should be stored at their offsets. [HVX 128-byte vector: predicated scattering with `Q6_vscatter_QRMVhV`, `Q6_vscatter_QRMVwV` and `Q6_vscatter_QRMWwV`](vscatter-with-predicate.md).
- Open when a vector is stored where a predicate is set, or where it is clear, optionally with the `:nt` hint. [HVX 128-byte vector: conditional stores with `Q6_vmem_QRIV`, `Q6_vmem_QnRIV` and their `nt` forms](vmem-store-by-predicate.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
