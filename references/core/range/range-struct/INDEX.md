# `std::range::Range` struct (`start..end`)

- Open when working with `Range`, a (half-open) range bounded inclusively below and exclusively above. [`std::range::Range` struct](range-struct.md).
- Open when the newer `start..end` type should be walked through without giving it up. [`std::range::Range`: `iter`](iter.md).
- Open when a value is tested against the newer `start..end` type, with integers, floats and `NaN` as examples. [`std::range::Range`: `contains`](contains.md).
- Open when the newer `start..end` type may hold nothing because its limits are reversed or incomparable. [`std::range::Range`: `is_empty`](is-empty.md).
- Open when a bound or conversion on the newer `start..end` type fails to compile, or its limits are references to an unsized type. [Traits implemented by `std::range::Range`, with `RangeBounds` for unsized types](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
