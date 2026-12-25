# AltiVec shifts and rotates

- Open when integer lanes move left, right with zeros or right with sign copies, by a count for each lane. [AltiVec lane shifts: `vec_sl`, `vec_sr` and `vec_sra`](vec-sl-vec-sr-and-vec-sra.md).
- Open when bits that leave an integer lane at the top must return at the bottom. [AltiVec lane rotate: `vec_rl`](vec-rl-rotate-left.md).
- Open when code that uses the long shifts moves between big-endian and little-endian targets. [AltiVec long shifts: `vec_sll` and `vec_srl`](vec-sll-and-vec-srl.md).
- Open when a vector moves by whole bytes and the place of the shift count on big-endian and little-endian targets matters. [AltiVec shifts by octets: `vec_slo` and `vec_sro`](vec-slo-and-vec-sro.md).
- Open when every byte moves by its own number of bits and the `power9-altivec` feature is available. [AltiVec shift by a different count for each byte: `vec_slv` and `vec_srv`](vec-slv-and-vec-srv.md).
- Open when 16 bytes are taken from the middle of a pair, at a constant byte or word offset. [AltiVec shift of two joined vectors: `vec_sld` and `vec_sldw`](vec-sld-and-vec-sldw.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
