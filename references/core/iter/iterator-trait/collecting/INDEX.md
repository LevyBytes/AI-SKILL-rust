# `Iterator`: collecting and partitioning

- Open when items must become a `Vec`, `String`, `HashMap` or a `Result` of a collection. [`Iterator`: `collect`](collect.md).
- Open when the target type cannot be inferred, a turbofish is needed or the first error should win. [`Iterator::collect`: type hints, strings and collecting into `Result`](collect-type-hints-and-results.md).
- Open when collection stops at the first failure and the iterator should stay usable. [`Iterator`: `try_collect`](try-collect.md).
- Open when items are appended to a collection that already exists. [`Iterator`: `collect_into`](collect-into.md).
- Open when items are split into two collections by a yes or no test. [`Iterator`: `partition`](partition.md).
- Open when matching items must come before the others without a new allocation, or that arrangement is checked. [`Iterator`: `partition_in_place` and `is_partitioned`](partition-in-place-and-is-partitioned.md).
- Open when an iterator of pairs is split into two collections. [`Iterator`: `unzip`](unzip.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
