# Intrinsics that hint to the optimizer

- Open when an address will soon be read, written or executed and should be pulled into the cache with a chosen locality. [Prefetch intrinsics: `prefetch_read_data`, `prefetch_write_data`, `prefetch_read_instruction` and `prefetch_write_instruction`](prefetching-data-and-instructions.md).
- Open when promising the optimizer that a condition holds or code never runs, or hiding a value from it in a benchmark. [Intrinsics about facts: `unreachable`, `assume` and `black_box`](unreachable-assume-and-black-box.md).
- Open when telling the optimizer which way a branch usually goes, or that it cannot be predicted. [Branch intrinsics: `likely`, `unlikely`, `cold_path` and `select_unpredictable`](branch-hints-likely-cold-path-and-select.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
