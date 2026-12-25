# Hexagon scalar: selects, combining and lane shuffles

- Open when moving a register, pair or constant, replacing only the high or low half of a register, or sending a register to a predicate. [Hexagon scalar: copying registers and loading immediates with `Q6_R_equals_R`, `Q6_R_equals_I` and `Q6_Rh_equals_I`](equals-register-transfer.md).
- Open when building a register from two halfwords, or a register pair from two registers or immediates. [Hexagon scalar: joining halves with `combine`](combine.md).
- Open when the high halves and the low halves of two registers should be grouped in a pair. [Hexagon scalar: packing high and low halfwords with `packhl`](packhl.md).
- Open when the bytes inside one register should be reordered. [Hexagon scalar: swizzling bytes with `swiz`](swiz.md).
- Open when replacing a branch by a conditional select between registers or immediates. [Hexagon scalar: choosing a word by predicate with `Q6_R_mux_pRR`, `Q6_R_mux_pRI`, `Q6_R_mux_pIR` and `Q6_R_mux_pII`](mux.md).
- Open when two register pairs are merged under the mask a packed compare produced. [Hexagon scalar: choosing lanes by predicate with `Q6_P_vmux_pPP`](vmux.md).
- Open when the even or odd bytes or halfwords of two register pairs should be brought together in one. [Hexagon scalar: shuffling even or odd lanes with `shuffeb`, `shuffob`, `shuffeh` and `shuffoh`](shuffeb-shuffob-shuffeh-and-shuffoh.md).
- Open when a pair should be taken from two others at a byte offset given by an immediate or a predicate. [Hexagon scalar: byte alignment across two pairs with `valignb`](valignb.md).
- Open when a pair should start with bytes of one pair and continue with another, the count given by an immediate or a predicate. [Hexagon scalar: splicing bytes of two pairs with `vspliceb`](vspliceb.md).
- Open when one byte or halfword should fill every lane of a register or pair. [Hexagon scalar: broadcasting with `vsplatb` and `vsplath`](vsplatb-and-vsplath.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
