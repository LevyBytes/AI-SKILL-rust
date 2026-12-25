# `Iterator`: advancing by hand

- Open when items are fetched by hand, or the one required method must be implemented. [`Iterator`: `next`](next.md).
- Open when the next `N` items should arrive together as an array. [`Iterator`: `next_chunk`](next-chunk.md).
- Open when the lower and upper number of remaining items helps to reserve capacity, or an implementation must report it correctly. [`Iterator`: `size_hint`](size-hint.md).
- Open when `n` items are thrown away eagerly and a shortfall must be reported. [`Iterator`: `advance_by`](advance-by.md).
- Open when the item at a position is wanted, and repeated calls continue after it. [`Iterator`: `nth`](nth.md).
- Open when an adapter should consume only part of an iterator that is used again afterwards. [`Iterator`: `by_ref`](by-ref.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
