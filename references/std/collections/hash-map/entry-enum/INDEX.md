# `std::collections::hash_map::Entry` enum, with its methods

- Open when reading the declaration and main documentation of `Entry`, a view into a single entry in a map, which may either be vacant or occupied. [`std::collections::hash_map::Entry` enum](entry-enum.md).
- Open when counting or grouping by key, where a missing key starts with a given or default value. [`hash_map::Entry`: `or_insert` and `or_default`](or-insert-and-or-default.md).
- Open when the value for a missing key is costly and should be computed only then, possibly from the key. [`hash_map::Entry`: `or_insert_with` and `or_insert_with_key`](or-insert-with-and-or-insert-with-key.md).
- Open when computing the value for a missing key can fail and the error should be returned. [`hash_map::Entry`: `or_try_insert_with` and `or_try_insert_with_key`](or-try-insert-with-and-or-try-insert-with-key.md).
- Open when `Entry` code must return a reference to this entry's key. [`std::collections::hash_map::Entry`: `key`](key.md).
- Open when an existing value should change and a missing one be filled in by a following `or_insert`. [`std::collections::hash_map::Entry`: `and_modify`](and-modify.md).
- Open when `Entry` code must set the value of the entry, and return an `OccupiedEntry`. [`std::collections::hash_map::Entry`: `insert_entry`](insert-entry.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
