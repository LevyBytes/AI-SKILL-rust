# `std::collections::btree_map` module: `BTreeMap` and its helper types

- Open when calling a method of `BTreeMap`: creating, inserting, looking up, removing, splitting or iterating. [`std::collections::BTreeMap` struct, with its methods and its trait implementations](btree-map-struct/INDEX.md).
- Open when working with `Entry`, a view into a single entry in a map, which may either be vacant or occupied. [`std::collections::btree_map::Entry` enum, with its methods](entry-enum/INDEX.md).
- Open when working with `OccupiedEntry`, a view into an occupied entry in a `BTreeMap`. [`std::collections::btree_map::OccupiedEntry` struct, with its methods](occupied-entry-struct/INDEX.md).
- Open when working with `VacantEntry`, a view into a vacant entry in a `BTreeMap`. [`std::collections::btree_map::VacantEntry` struct, with its methods](vacant-entry-struct/INDEX.md).
- Open when working with `CursorMut`, a cursor over a `BTreeMap` with editing operations. [`std::collections::btree_map::CursorMut` struct, with its methods](cursor-mut-struct/INDEX.md).
- Open when working with `CursorMutKey`, a cursor over a `BTreeMap` with editing operations, and which allows mutating the key of elements. [`std::collections::btree_map::CursorMutKey` struct, with its methods](cursor-mut-key-struct/INDEX.md).
- Open when naming or storing an iterator that a `BTreeMap` method returns: over entries, keys, values or a range. [`btree_map`: iterator types](iterators/INDEX.md).
- Open when working with `OccupiedError`, the error returned by `try_insert` when the key already exists. [`std::collections::btree_map::OccupiedError` struct](occupied-error-struct.md).
- Open when working with `Cursor`, a cursor over a `BTreeMap`. [`std::collections::btree_map::Cursor` struct](cursor-struct.md).
- Open when working with `UnorderedKeyError`: error type returned by `CursorMut::insert_before` and `CursorMut::insert_after` if the key being inserted is not properly ordered with regards to adjacent keys. [`std::collections::btree_map::UnorderedKeyError` struct](unordered-key-error-struct.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
