# `slice`: moving elements within the slice

- Open when exchanging two elements by index, with a panic or undefined behavior for a bad one. [`slice`: `swap` and `swap_unchecked`](swap-and-swap-unchecked.md).
- Open when turning the order of all elements around in place. [`slice`: `reverse`](reverse.md).
- Open when separating consecutive duplicates in place by `PartialEq` and getting both the unique part and the duplicates. [`slice`: `partition_dedup`](partition-dedup.md).
- Open when separating consecutive duplicates in place where a closure or a computed key decides what counts as equal. [`slice`: `partition_dedup_by` and `partition_dedup_by_key`](partition-dedup-by-and-partition-dedup-by-key.md).
- Open when moving elements from one end to the other in place, on a whole slice or a part of it. [`slice`: `rotate_left` and `rotate_right`](rotate-left-and-rotate-right.md).
- Open when moving all elements `N` places to the front, with `N` new ones at the end and the old ones returned. [`slice`: `shift_left`](shift-left.md).
- Open when moving all elements `N` places to the back, with `N` new ones at the front and the old ones returned. [`slice`: `shift_right`](shift-right.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
