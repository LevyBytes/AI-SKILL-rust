# LASX lane inserts, broadcasts and shuffles

- Open when one lane is replaced by a scalar integer and the others stay. [LASX insert from a general register: `lasx_xvinsgr2vr`](xvinsgr2vr-insert-scalar.md).
- Open when one lane must be read out as a scalar integer, with sign or zero extension. [LASX extract to a general register: `lasx_xvpickve2gr`](xvpickve2gr-extract-scalar.md).
- Open when one 32-bit or 64-bit lane is replaced by element 0 of a second vector. [LASX insert of another vector's lowest lane: `lasx_xvinsve0`](xvinsve0-insert-lowest-lane.md).
- Open when a single 32-bit or 64-bit integer or float is selected by an immediate and stays in a vector register. [LASX pick of one lane into a vector: `lasx_xvpickve`](xvpickve-pick-one-lane.md).
- Open when one element is copied to other positions and its index is an integer variable. [LASX broadcast of a lane chosen at run time: `lasx_xvreplve`](xvreplve-broadcast-variable-lane.md).
- Open when an element is repeated and its index is known at compile time. [LASX broadcast of a fixed lane within 128 bits: `lasx_xvrepl128vei`](xvrepl128vei-broadcast-fixed-lane.md).
- Open when element 0, from a byte up to 128 bits wide, must be repeated across the register. [LASX broadcast of the lowest lane: `lasx_xvreplve0`](xvreplve0-broadcast-lowest-lane.md).
- Open when elements are rearranged under the control of another vector, or doublewords of two vectors by an immediate. [LASX shuffle controlled by a vector: `lasx_xvshuf`, with `lasx_xvshuf4i_d`](xvshuf-shuffle-by-vector.md).
- Open when elements are rearranged in groups of four and the order is an immediate. [LASX shuffle by a constant: `lasx_xvshuf4i`](xvshuf4i-shuffle-by-constant.md).
- Open when words are rearranged by a vector, or words, doublewords or 128-bit parts by an immediate. [LASX permute: `lasx_xvperm_w` and `lasx_xvpermi`](xvperm-and-xvpermi.md).
- Open when an element is extracted from one register and inserted into another under a single immediate. [LASX move of one lane between vectors: `lasx_xvextrins`](xvextrins-extract-and-insert.md).
- Open when every second element of two vectors is kept. [LASX pick of even or odd lanes: `lasx_xvpickev` and `lasx_xvpickod`](xvpickev-and-xvpickod.md).
- Open when elements of two vectors must alternate. [LASX interleave of low or high halves: `lasx_xvilvl` and `lasx_xvilvh`](xvilvl-and-xvilvh.md).
- Open when the elements at even positions, or those at odd positions, of two vectors are combined. [LASX pack of even or odd lanes: `lasx_xvpackev` and `lasx_xvpackod`](xvpackev-and-xvpackod.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
