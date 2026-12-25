# `std::collections::btree_map::Entry` enum, with its methods

- Open when reading the declaration and main documentation of `Entry`, a view into a single entry in a map, which may either be vacant or occupied. [`std::collections::btree_map::Entry` enum](entry-enum.md).
- Open when a map value should be created if its key is missing and then used through `&mut V`. [`std::collections::btree_map::Entry`: filling a vacant entry with `or_insert`, `or_insert_with`, `or_insert_with_key` and `or_default`](or-insert-or-insert-with-and-or-default.md).
- Open when computing the missing map value can fail and the error should be returned. [`std::collections::btree_map::Entry`: fallible defaults with `or_try_insert_with` and `or_try_insert_with_key`](or-try-insert-with-and-or-try-insert-with-key.md).
- Open when the key of an entry is read, whether or not the map holds it. [`std::collections::btree_map::Entry`: `key`](key.md).
- Open when an existing map value is changed before a possible insert into the entry. [`std::collections::btree_map::Entry`: `and_modify`](and-modify.md).
- Open when a value is stored whether or not the map had one, and the occupied entry is needed next. [`std::collections::btree_map::Entry`: `insert_entry`](insert-entry.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
