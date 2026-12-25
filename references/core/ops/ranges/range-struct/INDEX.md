# `std::ops::Range` struct (`start..end`)

- Open when working with `Range`, a (half-open) range bounded inclusively below and exclusively above (`start..end`). [`std::ops::Range` struct](range-struct.md).
- Open when code tests whether a value lies in `start..end`, with integers, floats and `NaN` as examples. [`Range`: `contains`](contains.md).
- Open when a half-open range may hold nothing because its limits are equal, reversed or incomparable. [`Range`: `is_empty`](is-empty.md).
- Open when a bound or conversion on `start..end` fails to compile, or its limits are references to an unsized type. [Traits implemented by `Range`, with `RangeBounds` for unsized types](implemented-traits.md).
- Open when slicing panics because a limit is out of bounds or the start is past the end, or a string is cut inside a character. [`Range`: indexing slices and `str` with `[start..end]`](slice-index-for-slices-and-str.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
