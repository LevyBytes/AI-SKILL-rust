# `std::cmp::Ord` trait, with its methods

- Open when a type should be sortable, and `cmp` must agree with the other comparison traits. [`std::cmp::Ord` trait and the laws of a total order](ord-trait-and-corollaries.md).
- Open when sorting depends on the declaration order of fields, variants or their discriminants. [`Ord`: the order that `#[derive]` produces](deriving-ord.md).
- Open when it is unclear how two sequences of different lengths, or an empty one, compare. [`Ord`: lexicographical comparison](lexicographical-comparison.md).
- Open when a type is ordered by chosen fields, or its order breaks the rules of the trait. [`Ord`: implementing it by hand, and incorrect implementations](implementing-ord.md).
- Open when two values must yield `Less`, `Equal` or `Greater`. [`Ord`: `cmp`](cmp.md).
- Open when the larger or smaller of two values is picked with a method call. [`Ord`: `max` and `min`](max-and-min.md).
- Open when a value must be kept between two limits, given as two arguments or as a range. [`Ord`: `clamp` and `clamp_to`](clamp-and-clamp-to.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
