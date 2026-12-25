# Serialization in rustc

- Open when a compiler type should be serializable and the right derive among `TyEncodable` and `MetadataEncodable` must be chosen. [Serialization in rustc: the `Encodable` and `Decodable` traits and derive macros](encodable-and-decodable.md).
- Open when a type with `'tcx` data cannot be decoded without the arena, or encoding differs per encoder. [Encoding and decoding arena allocated types, `Ty` shorthands and `DefId`](arena-types-shorthands-and-def-id.md).
- Open when part of a crate's metadata should be decoded only when it is read. [`LazyValue<T>`, `LazyArray<T>` and `LazyTable<I, T>`](lazy-value-in-crate-metadata.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
