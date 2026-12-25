# AltiVec comparisons and predicates

- Open when a lane mask must show where two vectors match or differ. [AltiVec equality masks: `vec_cmpeq` and `vec_cmpne`](vec-cmpeq-and-vec-cmpne.md).
- Open when a lane mask must show which lanes are smaller or larger than those of another vector. [AltiVec ordering masks: `vec_cmplt`, `vec_cmple`, `vec_cmpgt` and `vec_cmpge`](vec-cmplt-vec-cmple-vec-cmpgt-and-vec-cmpge.md).
- Open when floats are checked against limits, per lane or for the whole vector. [AltiVec bounds checks: `vec_cmpb`, `vec_all_in` and `vec_any_out`](vec-cmpb-vec-all-in-and-vec-any-out.md).
- Open when a branch depends on whether every lane or some lane matches or differs. [AltiVec equality predicates: `vec_all_eq`, `vec_any_eq`, `vec_all_ne` and `vec_any_ne`](vec-all-eq-vec-any-eq-and-ne-forms.md).
- Open when a branch depends on whether every lane or some lane is smaller than, or at most, another. [AltiVec less-than predicates: `vec_all_lt`, `vec_any_lt`, `vec_all_le` and `vec_any_le`](vec-all-lt-vec-any-lt-and-le-forms.md).
- Open when a branch depends on whether every lane or some lane is larger than, or at least, another. [AltiVec greater-than predicates: `vec_all_gt`, `vec_any_gt`, `vec_all_ge` and `vec_any_ge`](vec-all-gt-vec-any-gt-and-ge-forms.md).
- Open when a branch depends on whether every lane or some lane fails a less-than or less-or-equal test. [AltiVec not-less-than predicates: `vec_all_nlt`, `vec_any_nlt`, `vec_all_nle` and `vec_any_nle`](vec-all-nlt-vec-any-nlt-and-nle-forms.md).
- Open when a branch depends on whether every lane or some lane fails a greater-than or greater-or-equal test. [AltiVec not-greater-than predicates: `vec_all_ngt`, `vec_any_ngt`, `vec_all_nge` and `vec_any_nge`](vec-all-ngt-vec-any-ngt-and-nge-forms.md).
- Open when a branch depends on whether float lanes hold ordinary numbers. [AltiVec NaN predicates: `vec_all_nan`, `vec_any_nan`, `vec_all_numeric` and `vec_any_numeric`](vec-all-nan-vec-any-nan-and-numeric-forms.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
