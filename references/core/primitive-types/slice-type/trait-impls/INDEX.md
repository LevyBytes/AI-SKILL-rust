# `slice`: trait implementations

- Open when a bound needs `Index`, `AsRef`, `PartialEq`, `Hash`, `Debug` or `IntoIterator` for a slice. [Traits implemented by `slice`: indexing, conversion, comparison, formatting and iteration](index-conversion-comparison-and-iterator-impls.md).
- Open when `try_into` turns a slice into `[T; N]` or `&[T; N]`, or fails because the length differs. [`slice`: `TryFrom` slices for arrays and array references](try-from-slices-to-arrays.md).
- Open when writing into a fixed byte buffer, or turning a mutable slice into a read buffer. [`slice`: `Write` for `&mut [u8]` and `From` for `BorrowedBuf`](impl-write-and-from-for-borrowed-buf.md).
- Open when sorting or comparing slices in dictionary order, creating an empty one, or searching a string for any of several characters. [`slice`: `Ord`, `PartialOrd`, `Default` and `Pattern` for `&[char]`](impl-ord-default-and-pattern.md).
- Open when asking which index and range types `[]` and `get` accept, or when an index panics. [`slice`: `SliceIndex<[T]>` implementations](impl-slice-index.md).
- Open when looking up the full list of types that index a slice, such as `Clamp`, `Last` and pairs of `Bound`. [Traits implemented by `slice`: `SliceIndex`, `Write` and `SlicePattern`](slice-index-and-slice-pattern-impls.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
