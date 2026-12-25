# LSX lane inserts, broadcasts and shuffles

- Open when one lane is replaced by a scalar integer and the others stay. [LSX insert from a general register: `lsx_vinsgr2vr`](vinsgr2vr-insert-scalar.md).
- Open when one lane must be read out as a scalar integer, with sign or zero extension. [LSX extract to a general register: `lsx_vpickve2gr`](vpickve2gr-extract-scalar.md).
- Open when one element is copied to other positions and its index is an integer variable. [LSX broadcast of a lane chosen at run time: `lsx_vreplve`](vreplve-broadcast-variable-lane.md).
- Open when one element is copied to all positions and its index is known at compile time. [LSX broadcast of a fixed lane: `lsx_vreplvei`](vreplvei-broadcast-fixed-lane.md).
- Open when elements are rearranged under the control of another vector instead of an immediate. [LSX shuffle controlled by a vector: `lsx_vshuf`](vshuf-shuffle-by-vector.md).
- Open when elements are rearranged in groups of four and the order is an immediate. [LSX shuffle by a constant: `lsx_vshuf4i`](vshuf4i-shuffle-by-constant.md).
- Open when 32-bit elements of two vectors are rearranged by an immediate. [LSX permute of words: `lsx_vpermi_w`](vpermi-w-permute-words.md).
- Open when an element is extracted from one register and inserted into another under a single immediate. [LSX move of one lane between vectors: `lsx_vextrins`](vextrins-extract-and-insert.md).
- Open when every second element of two vectors is kept. [LSX pick of even or odd lanes: `lsx_vpickev` and `lsx_vpickod`](vpickev-and-vpickod.md).
- Open when elements of two vectors must alternate. [LSX interleave of low or high halves: `lsx_vilvl` and `lsx_vilvh`](vilvl-and-vilvh.md).
- Open when the elements at even positions, or those at odd positions, of two vectors are combined. [LSX pack of even or odd lanes: `lsx_vpackev` and `lsx_vpackod`](vpackev-and-vpackod.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
