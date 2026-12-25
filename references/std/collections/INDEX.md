# `std::collections` module

- Open when storing values under keys in a `HashMap`, choosing its hasher, or naming the type of a map's iterator or entry. [`std::collections::hash_map` module](hash-map/INDEX.md).
- Open when storing unique values in a `HashSet`, combining sets, or naming the type of a set's iterator or entry. [`std::collections::hash_set` module](hash-set/INDEX.md).
- Open when an item of `std::collections` is not listed here because `alloc` defines it, such as `std::collections::vec_deque`, `std::collections::binary_heap` and `std::collections::TryReserveErrorKind`. [`alloc::collections`](../../alloc/collections/INDEX.md).
- Open when choosing between `Vec`, `VecDeque`, `LinkedList`, `HashMap`, `BTreeMap`, a set and `BinaryHeap`. [`std::collections` module: when to use which collection](choosing-a-collection.md).
- Open when comparing how fast `get`, `insert`, `remove`, `append` and `range` are on lists and maps. [`std::collections`: cost of operations](performance.md).
- Open when a collection reallocates too often or keeps memory it no longer needs. [`std::collections`: capacity management](capacity-management.md).
- Open when choosing whether a loop borrows, modifies or consumes a collection, or converting one collection into another. [`std::collections`: iterating with `iter`, `iter_mut` and `into_iter`](iterators.md).
- Open when counting occurrences or updating a map only if a key is present or absent, without searching twice. [`std::collections`: the `entry` API](entries.md).
- Open when a map's key compares equal but carries other data, and that data stays old after `insert`. [`std::collections`: `insert` does not replace an equal key](insert-and-complex-keys.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
