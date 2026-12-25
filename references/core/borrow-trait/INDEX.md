# `std::borrow::Borrow` trait

- Open when a lookup should accept a borrowed form of its key with the same `Eq`, `Ord` and `Hash`, or `AsRef` is the alternative. [`std::borrow::Borrow` trait and its `borrow` method](borrow-trait-and-method.md).
- Open when it is unclear why `map.get("key")` works with `String` keys. [`Borrow`: how `HashMap` uses it in `insert` and `get`](hash-map-lookup-signatures.md).
- Open when a wrapper such as a case-insensitive string may or may not implement the trait for `str`. [`Borrow`: why the key and its borrowed form must hash alike](matching-hash-and-eq-for-borrowed-keys.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
