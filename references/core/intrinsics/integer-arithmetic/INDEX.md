# Integer arithmetic intrinsics

- Open when the smaller or larger of two generic integers is needed, signed or unsigned by type. [Integer intrinsics: `integer_min` and `integer_max`](integer-min-and-integer-max.md).
- Open when tracing how `cmp` on primitive types is compiled. [`std::intrinsics::three_way_compare`: `Ordering` of two integers or characters](three-way-compare-function.md).
- Open when the wrapped result and a flag are both needed, the base of the `overflowing_` and `checked_` methods. [Overflow-reporting intrinsics: `add_with_overflow`, `sub_with_overflow` and `mul_with_overflow`](add-sub-and-mul-with-overflow.md).
- Open when big-integer code needs both halves of `a * b + c + d`. [`std::intrinsics::carrying_mul_add`: full-width multiplication with carries](carrying-mul-add-function.md).
- Open when the divisor is known to be nonzero, or to divide evenly, and the check should go. [Division intrinsics: `exact_div`, `unchecked_div` and `unchecked_rem`](exact-and-unchecked-division.md).
- Open when overflow has been ruled out by hand and would be undefined behavior. [Unchecked arithmetic: `unchecked_add`, `unchecked_sub` and `unchecked_mul`](unchecked-add-sub-and-mul.md).
- Open when results should be taken modulo the type's range, the intrinsics behind the methods of the same names. [Wrapping arithmetic: `wrapping_add`, `wrapping_sub` and `wrapping_mul`](wrapping-add-sub-and-mul.md).
- Open when a result past the numeric bounds should stop at the smallest or largest value. [Saturating arithmetic: `saturating_add` and `saturating_sub`](saturating-add-and-sub.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
