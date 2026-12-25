# s390x comparisons, predicates and class tests

- Open when a lane mask must show where two vectors match or differ. [s390x equality masks: `vec_cmpeq` and `vec_cmpne`](vec-cmpeq-and-vec-cmpne.md).
- Open when a lane mask must show which lanes are smaller or larger than those of another vector. [s390x ordering masks: `vec_cmplt`, `vec_cmple`, `vec_cmpgt` and `vec_cmpge`](vec-cmplt-vec-cmple-vec-cmpgt-and-vec-cmpge.md).
- Open when a branch depends on whether every lane or some lane matches or differs. [s390x equality predicates: `vec_all_eq`, `vec_any_eq`, `vec_all_ne` and `vec_any_ne`](vec-all-eq-vec-any-eq-and-ne-forms.md).
- Open when a branch depends on whether every lane or some lane is smaller than, or at most, another. [s390x less-than predicates: `vec_all_lt`, `vec_any_lt`, `vec_all_le` and `vec_any_le`](vec-all-lt-vec-any-lt-and-le-forms.md).
- Open when a branch depends on whether every lane or some lane is larger than, or at least, another. [s390x greater-than predicates: `vec_all_gt`, `vec_any_gt`, `vec_all_ge` and `vec_any_ge`](vec-all-gt-vec-any-gt-and-ge-forms.md).
- Open when a branch depends on whether every lane or some lane fails a less-than or less-or-equal test. [s390x not-less-than predicates: `vec_all_nlt`, `vec_any_nlt`, `vec_all_nle` and `vec_any_nle`](vec-all-nlt-vec-any-nlt-and-nle-forms.md).
- Open when a branch depends on whether every lane or some lane fails a greater-than or greater-or-equal test. [s390x not-greater-than predicates: `vec_all_ngt`, `vec_any_ngt`, `vec_all_nge` and `vec_any_nge`](vec-all-ngt-vec-any-ngt-and-nge-forms.md).
- Open when a branch depends on whether float lanes hold ordinary numbers. [s390x NaN predicates: `vec_all_nan`, `vec_any_nan`, `vec_all_numeric` and `vec_any_numeric`](vec-all-nan-vec-any-nan-and-numeric-forms.md).
- Open when lanes are tested for being zero, normal, subnormal, infinite, quiet NaN or signaling NaN, of either sign. [s390x floating-point class test: `vec_fp_test_data_class` and the `__VEC_CLASS_FP_*` constants](vec-fp-test-data-class-and-constants.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
