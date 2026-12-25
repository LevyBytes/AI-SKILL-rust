# HVX 128-byte vector: permutes, lookups, packing and element moves

- Open when one `HvxVector` of an `HvxVectorPair` is needed, or two vectors must become a pair. [HVX 128-byte vector: splitting and joining vector pairs with `Q6_V_hi_W`, `Q6_V_lo_W` and `Q6_W_vcombine_VV`](hi-lo-and-vcombine.md).
- Open when clearing or initializing an `HvxVector` or `HvxVectorPair`. [HVX 128-byte vector: all-zero vectors with `vzero`](vzero.md).
- Open when a value in a register should fill every byte, halfword or word lane. [HVX 128-byte vector: broadcasting a scalar with `vsplat`](vsplat.md).
- Open when one word leaves a vector for a general register, or a general register is written into a vector. [HVX 128-byte vector: moving one word with `vextract` and `vinsert`](vextract-and-vinsert.md).
- Open when one vector is taken from two others at an offset given by a scalar or a 3-bit immediate. [HVX 128-byte vector: alignment across two vectors with `valign` and `vlalign`](valign-and-vlalign.md).
- Open when a vector is rotated right by an amount in a scalar register. [HVX 128-byte vector: rotating a whole vector with `vror`](vror.md).
- Open when interleaved bytes or halfwords of one vector should be separated, or two vectors are dealt into one or into a pair. [HVX 128-byte vector: dealing lanes with `vdeal` and `vdeale`](vdeal-and-vdeale.md).
- Open when bytes or halfwords of one vector should be interleaved, or two vectors are shuffled into a pair under a scalar (`Q6_W_vshuff_VVR`). [HVX 128-byte vector: shuffling lanes with `vshuff`](vshuff.md).
- Open when the even, odd or both sets of byte or halfword lanes of two vectors are brought together, or two predicates are narrowed into one. [HVX 128-byte vector: shuffling even or odd lanes of two vectors with `vshuffe`, `vshuffo` and `vshuffoe`](vshuffe-vshuffo-and-vshuffoe.md).
- Open when a vector is rearranged through the network or its reverse, with a second vector as the other operand. [HVX 128-byte vector: delta network permutes with `vdelta` and `vrdelta`](vdelta-and-vrdelta.md).
- Open when byte lanes index a table of bytes, with a scalar or immediate selector, a `nomatch` form, or results ORed into an earlier lookup. [HVX 128-byte vector: byte table lookups with `vlut32` and `vlut32or`](vlut32-and-vlut32or.md).
- Open when byte lanes index a table of halfwords into a vector pair, with a scalar or immediate selector, a `nomatch` form, or results ORed into an earlier lookup. [HVX 128-byte vector: halfword table lookups with `vlut16` and `vlut16or`](vlut16-and-vlut16or.md).
- Open when two vectors of words or halfwords become one, by saturating each lane or by keeping its even or odd part. [HVX 128-byte vector: packing into narrower lanes with `vpack`, `vpacke` and `vpacko`](vpack-vpacke-and-vpacko.md).
- Open when bytes or halfwords of one vector spread over a pair of double-width lanes, or are ORed into one through `vunpacko`. [HVX 128-byte vector: unpacking into wider lanes with `vunpack` and `vunpackoor`](vunpack-and-vunpackoor.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
