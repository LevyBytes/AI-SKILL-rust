# Range types and range bound traits

- Open when a half-open range `start..end` is stored, iterated, tested or used to slice. [`std::ops::Range` struct (`start..end`)](range-struct/INDEX.md).
- Open when a range `start..=end` that contains its end is built, read, iterated or used to slice. [`std::ops::RangeInclusive` struct (`start..=end`)](range-inclusive-struct/INDEX.md).
- Open when a range `start..` without an end is stored, iterated or used to slice off the front. [`std::ops::RangeFrom` struct (`start..`)](range-from-struct/INDEX.md).
- Open when a range `..end` without a start is stored, tested or used to slice off the tail. [`std::ops::RangeTo` struct (`..end`)](range-to-struct/INDEX.md).
- Open when a range `..=end` that contains its end but has no start is stored, tested or used to slice. [`std::ops::RangeToInclusive` struct (`..=end`)](range-toinclusive-struct/INDEX.md).
- Open when the unbounded range `..` is used to take a whole slice or is passed as a bound. [`std::ops::RangeFull` struct (`..`)](range-full-struct/INDEX.md).
- Open when a function should accept any kind of range as an argument. [`std::ops::RangeBounds` trait, with its methods](range-bounds-trait/INDEX.md).
- Open when a range endpoint is included, excluded or missing, as in `BTreeMap::range`. [`std::ops::Bound` enum, with its methods](bound-enum/INDEX.md).
- Open when implementing, calling or bounding on `IntoBounds`: used to convert a range into start and end bounds, consuming the range by value. [`std::ops::IntoBounds` trait](into-bounds-trait.md).
- Open when a function such as `split_off` accepts only ranges that are open at one end. [`OneSidedRange` trait and `OneSidedRangeBound` enum](one-sided-range-and-one-sided-range-bound.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
