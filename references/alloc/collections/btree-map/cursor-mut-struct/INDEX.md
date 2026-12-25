# `std::collections::btree_map::CursorMut` struct, with its methods

- Open when reading the declaration and main documentation of `CursorMut`, a cursor over a `BTreeMap` with editing operations. [`std::collections::btree_map::CursorMut` struct](cursor-mut-struct.md).
- Open when the key and value on either side of a gap in a `BTreeMap` is read, with or without moving over it. [`std::collections::btree_map::CursorMut`: moving and looking with `next`, `prev`, `peek_next` and `peek_prev`](moving-and-peeking.md).
- Open when a read-only view of the same position is needed, or keys must be edited in place. [`std::collections::btree_map::CursorMut`: changing the cursor type with `as_cursor` and `with_mutable_key`](as-cursor-and-with-mutable-key.md).
- Open when a new entry goes into the current gap of a `BTreeMap`, with or without a check that the order holds. [`std::collections::btree_map::CursorMut`: inserting with `insert_after`, `insert_before`, `insert_after_unchecked` and `insert_before_unchecked`](insert-after-and-insert-before.md).
- Open when the key and value before or after the current gap should leave the map. [`std::collections::btree_map::CursorMut`: removing neighbors with `remove_next` and `remove_prev`](remove-next-and-remove-prev.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
