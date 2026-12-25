# Float comparison, minimum, maximum and clamping

- Open when limiting the absolute value of a float, so that it stays between `-limit` and `limit`. [Float types: `clamp_magnitude`](clamp-magnitude.md).
- Open when an example of `clamp_magnitude` with values of `f16` or `f128` is needed. [Float types: examples of `clamp_magnitude` for `f16` and `f128`](clamp-magnitude-examples.md).
- Open when limiting a float with a range value that may be open on one side, such as `min..` or `..=max`. [Float types: `clamp_to`](clamp-to.md).
- Open when limiting a float to a minimum and a maximum, or asking what happens for a NaN value or a reversed interval. [Float types: `clamp`](clamp.md).
- Open when picking the larger or smaller of two float values where a number should win over NaN. [Float types: `max` and `min`, which ignore NaN](max-and-min.md).
- Open when an example of `max` or `min` with values of `f16`, `f32` or `f128` is needed. [Float types: examples of `max` and `min` for `f16`, `f32` and `f128`](max-and-min-examples.md).
- Open when picking the larger or smaller of two float values where any NaN must reach the result and -0.0 must order below +0.0. [Float types: `maximum` and `minimum`, which propagate NaN](maximum-and-minimum.md).
- Open when an example of `maximum` or `minimum` with values of `f16`, `f32` or `f128` is needed. [Float types: examples of `maximum` and `minimum` for `f16`, `f32` and `f128`](maximum-and-minimum-examples.md).
- Open when sorting float values that may contain NaN, or when an API asks for a comparator that returns an `Ordering`. [Float types: `total_cmp`](total-cmp.md).
- Open when an example of `total_cmp` with values of `f16` or `f128` is needed. [Float types: examples of `total_cmp` for `f16` and `f128`](total-cmp-examples.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
