# `slice`: sorting and selecting in place

- Open when sorting a slice in place by `Ord` when the order of equal elements does not matter. [`slice`: `sort_unstable`](sort-unstable.md).
- Open when sorting a slice in place with a comparison closure, for example in descending order or by several fields. [`slice`: `sort_unstable_by`](sort-unstable-by.md).
- Open when sorting a slice in place by a value computed from each element, such as one field. [`slice`: `sort_unstable_by_key`](sort-unstable-by-key.md).
- Open when only an index range of the sorted result is needed, such as the ten smallest elements, ordered by `Ord`. [`slice`: `partial_sort_unstable`](partial-sort-unstable.md).
- Open when only an index range of the sorted result is needed and a comparison closure sets the order. [`slice`: `partial_sort_unstable_by`](partial-sort-unstable-by.md).
- Open when only an index range of the sorted result is needed and a value computed from each element sets the order. [`slice`: `partial_sort_unstable_by_key`](partial-sort-unstable-by-key.md).
- Open when finding a median or the nth smallest element in linear time without sorting the whole slice. [`slice`: `select_nth_unstable`](select-nth-unstable.md).
- Open when finding the nth element under a comparison closure, such as the nth largest, without a full sort. [`slice`: `select_nth_unstable_by`](select-nth-unstable-by.md).
- Open when finding the nth element by a value computed from each element, without a full sort. [`slice`: `select_nth_unstable_by_key`](select-nth-unstable-by-key.md).
- Open when checking or asserting that elements are already in order, for example before a binary search. [`slice`: `is_sorted`, `is_sorted_by` and `is_sorted_by_key`](is-sorted-is-sorted-by-and-is-sorted-by-key.md).
- Open when sorting a slice of floats that may contain NaN, in the order of `total_cmp`. [`slice`: `sort_floats` on `[f32]` and `[f64]`](sort-floats-on-f32-and-f64-slices.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
