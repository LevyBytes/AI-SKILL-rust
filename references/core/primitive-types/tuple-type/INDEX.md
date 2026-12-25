# Primitive type `tuple`: `(T, U, ..)`

- Open when a function should return more than one value, or an array should become a tuple. [Primitive type `tuple`: length, element types, access by position and examples](tuple-type.md).
- Open when a bound fails for a long tuple, or when checking which traits work for any number of items. [Primitive type `tuple`: which traits tuples implement, and up to which length](trait-implementations.md).
- Open when comparing or sorting by several fields through a tuple fails for more than twelve items. [`tuple`: `PartialEq`, `Eq`, `StructuralPartialEq`, `PartialOrd` and `Ord`](comparison-impls-up-to-twelve-items.md).
- Open when printing, hashing or defaulting a tuple fails because it holds more than twelve items. [`tuple`: `Debug`, `Hash`, `Default`, `ConstParamTy_` and `CloneFromCell`](debug-hash-and-default-impls-up-to-twelve-items.md).
- Open when feeding an iterator of tuples into several existing collections at once. [`tuple`: `Extend` for a tuple of collections](impl-extend.md).
- Open when calling `collect` on an iterator of tuples to fill several collections in one pass. [`tuple`: `FromIterator` for a tuple of collections](impl-from-iterator.md).
- Open when building a socket address from an IP address and a port, or converting an array to a tuple and back. [`tuple`: `From<(I, u16)>` for `SocketAddr`, and `From` between tuples and arrays](from-tuples-for-socket-addr-and-arrays.md).
- Open when slicing a string with start and end limits that are chosen at run time. [`tuple`: `SliceIndex<str>` for `(Bound<usize>, Bound<usize>)`](impl-slice-index-for-bound-pairs.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
