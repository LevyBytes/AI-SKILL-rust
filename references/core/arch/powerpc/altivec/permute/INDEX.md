# AltiVec and VSX permutes, merges and splats

- Open when a third vector decides which bytes of two others go where. [AltiVec byte permute: `vec_perm`](vec-perm-permute-bytes.md).
- Open when the high or low halves of two vectors are combined into one. [AltiVec merge of high or low halves: `vec_mergeh` and `vec_mergel`](vec-mergeh-and-vec-mergel.md).
- Open when one element of a vector, or a scalar variable, must fill every lane. [AltiVec broadcast: `vec_splat` and `vec_splats`](vec-splat-and-vec-splats.md).
- Open when every lane gets the same constant, given as an immediate. [AltiVec constant vectors: `vec_splat_s8`, `vec_splat_u8` and the 16-bit and 32-bit forms](vec-splat-constant-forms.md).
- Open when a single lane is replaced by a scalar or read out as one, and an index beyond the vector wraps. [AltiVec access to one element: `vec_insert` and `vec_extract`](vec-insert-and-vec-extract.md).
- Open when the even-numbered or odd-numbered elements of two vectors are combined into one. [VSX merge of even or odd elements: `vec_mergee` and `vec_mergeo`](vec-mergee-and-vec-mergeo.md).
- Open when two vectors are combined under the constant `DM` selector. [VSX doubleword permute: `vec_xxpermdi`](vec-xxpermdi-permute-doublewords.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
