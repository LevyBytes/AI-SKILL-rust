# `std::collections::btree_set::CursorMut` struct, with its methods

- Open when reading the declaration and main documentation of `CursorMut`, a cursor over a `BTreeSet` with editing operations. [`std::collections::btree_set::CursorMut` struct](cursor-mut-struct.md).
- Open when the element on either side of a gap in a `BTreeSet` is read, with or without moving over it. [`std::collections::btree_set::CursorMut`: moving and looking with `next`, `prev`, `peek_next` and `peek_prev`](moving-and-peeking.md).
- Open when a read-only view of the same position is needed, or the elements themselves must be edited in place. [`std::collections::btree_set::CursorMut`: changing the cursor type with `as_cursor` and `with_mutable_key`](as-cursor-and-with-mutable-key.md).
- Open when a new element goes into the current gap of a `BTreeSet`, with or without a check that the order holds. [`std::collections::btree_set::CursorMut`: inserting with `insert_after`, `insert_before`, `insert_after_unchecked` and `insert_before_unchecked`](insert-after-and-insert-before.md).
- Open when the element before or after the current gap should leave the set. [`std::collections::btree_set::CursorMut`: removing neighbors with `remove_next` and `remove_prev`](remove-next-and-remove-prev.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
