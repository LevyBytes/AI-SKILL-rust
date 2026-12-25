# s390x vector add, subtract and lane sums

- Open when adding lanes, or numbers of 128 bits and more with a carry. [s390x addition: `vec_add`, `vec_add_u128`, `vec_addc_u128`, `vec_adde_u128` and `vec_addec_u128`](vec-add-and-128-bit-add-with-carry.md).
- Open when subtracting lanes, or numbers of 128 bits and more with a borrow. [s390x subtraction: `vec_sub`, `vec_subc`, `vec_sub_u128`, `vec_subc_u128`, `vec_sube_u128` and `vec_subec_u128`](vec-sub-vec-subc-and-128-bit-borrow.md).
- Open when negating lanes, or taking their magnitude, extreme, mean or square root. [s390x operations on single lanes: `vec_neg`, `vec_abs`, `vec_nabs`, `vec_min`, `vec_max`, `vec_avg` and `vec_sqrt`](vec-neg-vec-abs-vec-min-vec-max-avg-and-sqrt.md).
- Open when adding up the lanes of a vector, or computing an internet checksum. [s390x sums over a vector: `vec_sum4`, `vec_sum2`, `vec_sum_u128` and `vec_checksum`](sums-across-lanes-and-vec-checksum.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
