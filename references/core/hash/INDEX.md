# `std::hash` module: `Hash`, `Hasher` and `BuildHasher`

- Open when a first complete example should compute a hash, with `#[derive(Hash)]` or a handwritten impl. [`std::hash` module: hashing a value](hash-module.md).
- Open when a type feeds its fields into a hasher, by derive or by hand. [`std::hash::Hash` trait, with its methods](hash-trait/INDEX.md).
- Open when a hash function is implemented, or data is fed into one and the result read. [`std::hash::Hasher` trait, with its methods](hasher-trait/INDEX.md).
- Open when a map or set creates its hashers, or many hashes should come from the same state. [`std::hash::BuildHasher` trait, with its methods](build-hasher-trait/INDEX.md).
- Open when working with `BuildHasherDefault`: used to create a default `BuildHasher` instance for types that implement `Hasher` and `Default`. [`std::hash::BuildHasherDefault` struct](build-hasher-default-struct.md).
- Open when working with `SipHasher`, an implementation of SipHash 2-4. [`std::hash::SipHasher` struct](sip-hasher-struct.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
