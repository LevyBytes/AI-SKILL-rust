# `std::ops::RangeInclusive` struct (`start..=end`)

- Open when working with `RangeInclusive`, a range bounded inclusively below and above (`start..=end`). [`std::ops::RangeInclusive` struct](range-inclusive-struct.md).
- Open when an inclusive range is built with a function call instead of the `..=` syntax. [`RangeInclusive`: `new`](new.md).
- Open when the two limits are read back, which is unspecified after the range has been iterated. [`RangeInclusive`: `start`, `end` and `into_inner`](start-end-and-into-inner.md).
- Open when code tests membership in `start..=end`, with integers, floats and `NaN` as examples. [`RangeInclusive`: `contains`](contains.md).
- Open when a range may hold nothing because its limits are reversed, incomparable or used up by iteration. [`RangeInclusive`: `is_empty`](is-empty.md).
- Open when a bound or conversion on `start..=end` fails to compile, or its limits are references to an unsized type. [Traits implemented by `RangeInclusive`, with `RangeBounds` for unsized types](implemented-traits.md).
- Open when a value of the older range type and `std::range::RangeInclusive` must be converted, and an exhausted range panics. [`ops::RangeInclusive`: conversion with `From`](from-new-range-type.md).
- Open when slicing panics because a limit is out of bounds or the start is past the end, or a string is cut inside a character. [`RangeInclusive`: indexing slices and `str` with `[start..=end]`](slice-index-for-slices-and-str.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
