# Integer powers, roots and logarithms

- Open when a power may not fit the type and the caller needs `None` or a flag. [Integer types: exponentiation that reports overflow with `checked_pow` and `overflowing_pow`](checked-pow-and-overflowing-pow.md).
- Open when code needs the rounded-down exponent for a base chosen at run time, and zero or negative input should panic or give `None`. [Integer types: logarithm in any base with `ilog` and `checked_ilog`](ilog-and-checked-ilog.md).
- Open when code needs the rounded-down number of decimal digits less one, and zero or negative input should panic or give `None`. [Integer types: logarithm in base 10 with `ilog10` and `checked_ilog10`](ilog10-and-checked-ilog10.md).
- Open when code needs the rounded-down position of the top set bit, and zero or negative input should panic or give `None`. [Integer types: logarithm in base 2 with `ilog2` and `checked_ilog2`](ilog2-and-checked-ilog2.md).
- Open when code needs a rounded-down root and the input may be negative. [Integer types: integer square root with `isqrt` and `checked_isqrt`](isqrt-and-checked-isqrt.md).
- Open when raising an integer to an integer exponent, or when overflow should panic whether or not overflow checks are enabled. [Integer types: exponentiation with `pow` and `strict_pow`](pow-and-strict-pow.md).
- Open when a power that does not fit the type should stop at the limit or keep the low bits. [Integer types: exponentiation that clamps or wraps with `saturating_pow` and `wrapping_pow`](saturating-pow-and-wrapping-pow.md).
- Open when unsigned integer code must return `true` if and only if `self == 2^k` for some unsigned integer `k`. [Unsigned integer types: `is_power_of_two`](is-power-of-two.md).
- Open when a capacity or size of an unsigned type must grow to a power of two that may not fit the type. [Unsigned integer types: rounding up to a power of two with `next_power_of_two`, `checked_next_power_of_two` and `wrapping_next_power_of_two`](next-power-of-two-checked-and-wrapping.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
