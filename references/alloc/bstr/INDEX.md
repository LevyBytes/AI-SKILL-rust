# `std::bstr` module: `ByteString` and `ByteStr::to_string`

- Open when owned text is mostly UTF-8 but may hold other bytes that must survive a round trip. [`std::bstr::ByteString` struct and the `bstr` module](byte-string-struct.md).
- Open when a byte string is converted to a `String` and invalid UTF-8 should be a `Result`, not replacement characters. [`ByteString` and `ByteStr`: `to_string`](to-string.md).
- Open when a bound, conversion or comparison with other byte and string types needs `ByteString` to implement a trait. [Traits implemented by `ByteString`: operators, conversions, comparison and markers](implemented-operator-and-conversion-traits.md).
- Open when a byte string is printed, or collected from an iterator. [Traits implemented by `ByteString`: formatting and iterators](implemented-formatting-and-iterator-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
