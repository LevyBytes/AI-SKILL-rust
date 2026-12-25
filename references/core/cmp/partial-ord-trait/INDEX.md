# `std::cmp::PartialOrd` trait, with its methods

- Open when `<` and `>` should work on a type, and they must agree with `partial_cmp` and `==`. [`std::cmp::PartialOrd` trait and the laws of a partial order](partial-ord-trait-and-corollaries.md).
- Open when a local type is ordered against one from the standard library, and it matters which side has the impl. [`PartialOrd`: implementations that involve another crate's type](implementing-for-foreign-types.md).
- Open when code relies on `<=` being reflexive, which `NaN` breaks. [`PartialOrd`: why `a <= a` can be false](strict-and-non-strict-partial-orders.md).
- Open when a derived comparison depends on the declaration order of fields, variants or their discriminants. [`PartialOrd`: the order that `#[derive]` produces](deriving-partial-ord.md).
- Open when a type needs `<` on chosen fields, or can delegate to `Ord` or a float. [`PartialOrd`: implementing it by hand](implementing-partial-ord.md).
- Open when a comparison says equal while `==` says different. [`PartialOrd`: an implementation that disagrees with `PartialEq`](disagreement-with-partial-eq.md).
- Open when the methods behind `<`, `<=`, `>` and `>=` are called directly or overridden. [`PartialOrd`: `lt`, `le`, `gt` and `ge`](lt-le-gt-and-ge.md).
- Open when two values such as floats may have no order and `None` must be handled. [`PartialOrd`: `partial_cmp`](partial-cmp.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
