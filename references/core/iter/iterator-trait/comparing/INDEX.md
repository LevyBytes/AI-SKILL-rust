# `Iterator`: comparing and checking order

- Open when two sequences with a total order need an `Ordering`, lexicographically or with a custom comparison. [`Iterator`: `cmp` and `cmp_by`](cmp-and-cmp-by.md).
- Open when two sequences hold floats or other values that may not be comparable. [`Iterator`: `partial_cmp` and `partial_cmp_by`](partial-cmp-and-partial-cmp-by.md).
- Open when two sequences are tested for the same items and length without collecting them. [`Iterator`: `eq`, `eq_by` and `ne`](eq-eq-by-and-ne.md).
- Open when one sequence must sort before or after another and a boolean is enough. [`Iterator`: `lt`, `le`, `gt` and `ge`](lt-le-gt-and-ge.md).
- Open when items are checked for ascending order, directly or through a comparator or key. [`Iterator`: `is_sorted`, `is_sorted_by` and `is_sorted_by_key`](is-sorted-is-sorted-by-and-by-key.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
