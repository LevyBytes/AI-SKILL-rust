# s390x vector permutes, splats and element access

- Open when bytes or lanes of one or two vectors should change places, for example to swap the byte order. [s390x reordering: `vec_perm`, `vec_mergeh`, `vec_mergel`, `vec_reve` and `vec_revb`](vec-perm-merge-and-reverse.md).
- Open when every lane should hold the same value: an existing lane, a scalar or a small constant. [s390x broadcasts: `vec_splat`, `vec_splats` and the constant forms `vec_splat_s8` to `vec_splat_u64`](vec-splat-broadcasts-and-constants.md).
- Open when reading or replacing one lane, or building a vector from one or two scalars or from memory. [s390x single elements: `vec_extract`, `vec_insert`, `vec_promote`, `vec_insert_and_zero`, `vec_load_pair` and `vec_gather_element`](single-elements-and-vectors-from-scalars.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
