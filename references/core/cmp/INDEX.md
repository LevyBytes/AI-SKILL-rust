# `std::cmp` module: equality, ordering, `min` and `max`

- Open when choosing between `PartialEq`, `Eq`, `PartialOrd`, `Ord`, `Ordering` and `Reverse`. [`std::cmp` module: which trait or function does what](cmp-module.md).
- Open when `==` and `!=` should work on a type, or between two types. [`std::cmp::PartialEq` trait, with its methods](partial-eq-trait/INDEX.md).
- Open when a type is used as a map key or needs `Ord`, and every value equals itself, unlike floats. [`std::cmp::Eq` trait and its derive macro](eq-trait-and-derive.md).
- Open when `<`, `<=`, `>` and `>=` should work on a type, also where some values have no order. [`std::cmp::PartialOrd` trait, with its methods](partial-ord-trait/INDEX.md).
- Open when a type should be sortable or usable as an ordered key. [`std::cmp::Ord` trait, with its methods](ord-trait/INDEX.md).
- Open when working with `Ordering`, the result of a comparison between two values. [`std::cmp::Ordering` enum](ordering-enum/INDEX.md).
- Open when `sort_by_key` or part of a sort key should run in descending order. [`std::cmp::Reverse` struct](reverse-struct.md).
- Open when implementing, calling or bounding on `ClampBounds`: trait for ranges supported by `Ord::clamp_to`. [`std::cmp::ClampBounds` trait](clamp-bounds-trait.md).
- Open when the smaller of two values is wanted, and which one is returned when they are equal. [`std::cmp::min` function](min-function.md).
- Open when the smaller of two values is decided by a comparison function or a derived key. [`std::cmp::min_by` and `min_by_key`](min-by-and-min-by-key-functions.md).
- Open when the larger of two values is wanted, and which one is returned when they are equal. [`std::cmp::max` function](max-function.md).
- Open when the larger of two values is decided by a comparison function or a derived key. [`std::cmp::max_by` and `max_by_key`](max-by-and-max-by-key-functions.md).
- Open when two values are needed as an ordered pair in one call. [`std::cmp::minmax` function](minmax-function.md).
- Open when two values are put in order by a comparison function or a derived key. [`std::cmp::minmax_by` and `minmax_by_key`](minmax-by-and-minmax-by-key-functions.md).
- Open when the minimum of three or more arguments is wanted in one call. [`std::cmp::smallest` function](smallest-function.md).
- Open when the maximum of three or more arguments is wanted in one call. [`std::cmp::largest` function](largest-function.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
