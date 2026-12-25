# Integer sign and absolute value

- Open when a signed integer must lose its sign and `MIN` has no positive twin: follow the build's overflow checks, always panic, or return an unsigned integer that always fits. [Signed integer types: absolute value with `abs`, `strict_abs` and `unsigned_abs`](abs-strict-abs-and-unsigned-abs.md).
- Open when the input may be `MIN` and the caller needs `None` or a flag. [Signed integer types: absolute value that reports overflow with `checked_abs` and `overflowing_abs`](checked-abs-and-overflowing-abs.md).
- Open when a value must stay between `-limit` and `limit`. [Signed integer types: `clamp_magnitude` to a symmetric range](clamp-magnitude.md).
- Open when `MIN` should become `MAX` or stay negative instead of causing a panic. [Signed integer types: absolute value that clamps or wraps with `saturating_abs` and `wrapping_abs`](saturating-abs-and-wrapping-abs.md).
- Open when code branches on whether a signed integer is below, at or above zero, or needs `-1`, `0` or `1`. [Signed integer types: testing the sign with `signum`, `is_positive` and `is_negative`](signum-is-positive-and-is-negative.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
