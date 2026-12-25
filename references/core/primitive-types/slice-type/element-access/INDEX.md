# `slice`: reading and borrowing single elements

- Open when reading or changing the element at either end of a slice that may be empty. [`slice`: `first`, `first_mut`, `last` and `last_mut`](first-first-mut-last-and-last-mut.md).
- Open when borrowing the leading `N` elements of a slice as an array reference. [`slice`: `first_chunk` and `first_chunk_mut`](first-chunk-and-first-chunk-mut.md).
- Open when borrowing the trailing `N` elements of a slice as an array reference. [`slice`: `last_chunk` and `last_chunk_mut`](last-chunk-and-last-chunk-mut.md).
- Open when an index or range may be out of bounds and the code wants `None` instead of a panic. [`slice`: `get` and `get_mut`](get-and-get-mut.md).
- Open when unsafe code indexes a slice without the bounds check, or when reviewing why such an access is sound. [`slice`: `get_unchecked` and `get_unchecked_mut`](get-unchecked-and-get-unchecked-mut.md).
- Open when unsafe code borrows several elements mutably and has already proved that the indices are in bounds and do not overlap. [`slice`: `get_disjoint_unchecked_mut`](get-disjoint-unchecked-mut.md).
- Open when borrowing several elements or ranges mutably at the same time, with overlap and bounds checked. [`slice`: `get_disjoint_mut`](get-disjoint-mut.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
