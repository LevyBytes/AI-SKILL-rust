# `std::collections::btree_set::CursorMutKey` struct, with its methods

- Open when reading the declaration and main documentation of `CursorMutKey`, a cursor over a `BTreeSet` with editing operations, and which allows mutating elements. [`std::collections::btree_set::CursorMutKey` struct](cursor-mut-key-struct.md).
- Open when the element on either side of a gap in a `BTreeSet` is read, with or without moving over it. [`std::collections::btree_set::CursorMutKey`: moving and looking with `next`, `prev`, `peek_next` and `peek_prev`](moving-and-peeking.md).
- Open when an editing cursor should be used as a read-only `Cursor` at the same position. [`std::collections::btree_set::CursorMutKey`: `as_cursor`](as-cursor.md).
- Open when a new element goes into the current gap of a `BTreeSet`, with or without a check that the order holds. [`std::collections::btree_set::CursorMutKey`: inserting with `insert_after`, `insert_before`, `insert_after_unchecked` and `insert_before_unchecked`](insert-after-and-insert-before.md).
- Open when the element before or after the current gap should leave the set. [`std::collections::btree_set::CursorMutKey`: removing neighbors with `remove_next` and `remove_prev`](remove-next-and-remove-prev.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
