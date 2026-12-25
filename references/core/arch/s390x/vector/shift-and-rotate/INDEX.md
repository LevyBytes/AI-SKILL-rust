# s390x vector shifts and rotates

- Open when each lane should be shifted or rotated by its own count or by one constant. [s390x lane shifts and rotates: `vec_sl`, `vec_sr`, `vec_sra`, `vec_rl` and `vec_rli`](lane-shifts-and-rotates.md).
- Open when all 128 bits should move together, by up to seven bits or by whole bytes. [s390x whole-vector shifts: `vec_sll`, `vec_srl`, `vec_sral`, `vec_slb`, `vec_srb` and `vec_srab`](whole-vector-shifts-by-bits-and-bytes.md).
- Open when 16 bytes are taken from the middle of a pair, at a constant byte, word or bit offset. [s390x shifts of two joined vectors: `vec_sld`, `vec_sldw`, `vec_sldb` and `vec_srdb`](vec-sld-vec-sldw-vec-sldb-and-vec-srdb.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
