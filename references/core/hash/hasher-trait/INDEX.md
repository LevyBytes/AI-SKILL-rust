# `std::hash::Hasher` trait, with its methods

- Open when a hash function should be implemented or used through its common interface. [`std::hash::Hasher` trait](hasher-trait.md).
- Open when raw bytes go into a hasher, or the one required input method must be implemented. [`Hasher`: `write`](write.md).
- Open when the 64-bit result is read, and the hasher is not reset by that. [`Hasher`: `finish`](finish.md).
- Open when a hasher handles unsigned numbers itself, or one is fed in directly. [`Hasher`: `write_u8`, `write_u16`, `write_u32`, `write_u64`, `write_u128` and `write_usize`](writing-unsigned-integers.md).
- Open when a hasher handles signed numbers itself, or one is fed in directly. [`Hasher`: `write_i8`, `write_i16`, `write_i32`, `write_i64`, `write_i128` and `write_isize`](writing-signed-integers.md).
- Open when a collection's `Hash` must keep `[a], [b, c]` and `[a, b], [c]` apart. [`Hasher`: `write_length_prefix`](write-length-prefix.md).
- Open when a hasher treats text specially, or a string must be hashed without colliding with its neighbors. [`Hasher`: `write_str`](write-str.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
