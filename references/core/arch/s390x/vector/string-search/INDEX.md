# s390x vector string and range search

- Open when a result vector must show which elements match, or do not match, any element of a second vector. [s390x membership masks: `vec_find_any_eq`, `vec_find_any_ne` and their `_cc` forms](vec-find-any-eq-and-vec-find-any-ne.md).
- Open when a search needs the position of an element that matches, or does not match, any element of a second vector. [s390x index of a set member: `vec_find_any_eq_idx`, `vec_find_any_ne_idx` and their `_cc` forms](vec-find-any-eq-idx-and-vec-find-any-ne-idx.md).
- Open when a search for any element of a second vector must also stop at a zero element. [s390x index of a set member or zero: `vec_find_any_eq_or_0_idx`, `vec_find_any_ne_or_0_idx` and their `_cc` forms](vec-find-any-eq-or-0-idx-and-ne-form.md).
- Open when a result vector must show which elements lie inside, or outside, given bounds. [s390x range masks: `vec_cmprg`, `vec_cmpnrg` and their `_cc` forms](vec-cmprg-and-vec-cmpnrg.md).
- Open when a search needs the position of an element inside, or outside, given bounds. [s390x index of an element in a range: `vec_cmprg_idx`, `vec_cmpnrg_idx` and their `_cc` forms](vec-cmprg-idx-and-vec-cmpnrg-idx.md).
- Open when a search by bounds must also stop at a zero element. [s390x index of an element in a range or zero: `vec_cmprg_or_0_idx`, `vec_cmpnrg_or_0_idx` and their `_cc` forms](vec-cmprg-or-0-idx-and-vec-cmpnrg-or-0-idx.md).
- Open when two vectors are compared side by side and the position of a match or mismatch is needed. [s390x index of an equal or different element: `vec_cmpeq_idx`, `vec_cmpne_idx` and their `_cc` forms](vec-cmpeq-idx-and-vec-cmpne-idx.md).
- Open when two vectors are compared side by side and the search must also stop at a zero element. [s390x index of an equal element, a different one or zero: `vec_cmpeq_or_0_idx`, `vec_cmpne_or_0_idx` and their `_cc` forms](vec-cmpeq-or-0-idx-and-vec-cmpne-or-0-idx.md).
- Open when one string must be located inside another, with or without a zero that ends it. [s390x substring search: `vec_search_string_cc` and `vec_search_string_until_zero_cc`](vec-search-string-cc-and-until-zero-form.md).
- Open when a string is copied from a vector up to its terminator, with or without a condition code. [s390x copy up to the first zero: `vec_cp_until_zero` and `vec_cp_until_zero_cc`](vec-cp-until-zero-copy-string-part.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
