# `std::range::RangeInclusive` struct (`start..=last`)

- Open when a uniformly distributed integer between two limits is drawn from a random source. [`std::range::RangeInclusive`: random numbers with `Distribution`](random-sampling/INDEX.md).
- Open when working with `RangeInclusive`, a range bounded inclusively below and above. [`std::range::RangeInclusive` struct](range-inclusive-struct.md).
- Open when a value is tested against the newer `start..=last` type, with integers, floats and `NaN` as examples. [`std::range::RangeInclusive`: `contains`](contains.md).
- Open when the newer `start..=last` type may hold nothing because its limits are reversed or incomparable. [`std::range::RangeInclusive`: `is_empty`](is-empty.md).
- Open when the newer `start..=last` type should be walked through without giving it up. [`std::range::RangeInclusive`: `iter`](iter.md).
- Open when a bound or conversion on the newer `start..=last` type fails to compile, or its limits are references to an unsized type. [Traits implemented by `std::range::RangeInclusive`, with `RangeBounds` for unsized types](implemented-traits.md).
- Open when a range written as `a..=b` in the older type must become the newer one, and an exhausted range panics. [`std::range::RangeInclusive`: conversion from the `std::ops` type](from-legacy-range-type.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
