# Rustdoc search

- Open when reading the raw JSON with its `n`, `t`, `q`, `i`, `f` and `p` fields. [Rustdoc search: `search_index.rs`, `search.js` and the search index format](index-format.md).
- Open when asking how entries at one position describe an item, its parent and its function signature. [Parallel arrays and indexed maps, and the fields `i`, `f` and `p`](parallel-arrays-and-parent-items.md).
- Open when decoding a compressed column of the search index. [Representing sparse columns: VLQ hex and roaring bitmaps](vlq-hex-and-roaring-bitmaps.md).
- Open when asking why result descriptions are downloaded separately and how the files are divided. [How descriptions are stored in shards](how-descriptions-are-stored.md).
- Open when a misspelled or partial query matches the wrong items first. [Searching by name: edit distance and ranking](searching-by-name.md).
- Open when a query such as `vec, usize -> bool` misses a function or is slow. [Searching by type: bloom filter and unification](searching-by-type.md).
- Open when an inlined item appears under two paths and should be shown once. [Re-exports and canonical paths in the index](re-exports.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
