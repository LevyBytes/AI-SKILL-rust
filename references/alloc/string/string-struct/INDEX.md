# `std::string::String` struct, with its methods and its trait implementations

- Open when working with `String`, a UTF-8–encoded, growable string. [`std::string::String` struct](string-struct.md).
- Open when indexing text by number fails, a slice panics off a character boundary, or byte and `char` counts differ. [`String`: UTF-8 encoding and why `s[0]` does not compile](utf8-encoding-and-indexing.md).
- Open when a `&String` is not accepted where a trait is implemented for `&str`, or `str` methods are called on a `String`. [`String`: `Deref` to `str` and passing `&String` as `&str`](deref-to-str.md).
- Open when a new string is created: empty, preallocated, or decoded from UTF-8 or UTF-16 data. [`String`: construction](construction/INDEX.md).
- Open when a string grows: appending, inserting, repeating a part or concatenating. [`String`: adding text](adding-text/INDEX.md).
- Open when characters leave a string: by position, by range, by pattern, by a test or all at once. [`String`: removing text](removing-text/INDEX.md).
- Open when `String` code manages allocation: reserving, reading or shrinking capacity. [`String`: capacity](capacity/INDEX.md).
- Open when a string is turned into, or made from, bytes, slices, boxes, C strings, shared pointers or raw parts. [`String`: conversions](conversions/INDEX.md).
- Open when text is built in a loop and the string reallocates, or its memory layout matters. [`String`: pointer, length and capacity](representation-and-growth.md).
- Open when code measures text or tests for an empty string, and bytes may differ from characters. [`String`: length in bytes with `len` and `is_empty`](len-and-is-empty.md).
- Open when a byte range of a string is exchanged in place for other text of any length. [`String`: `replace_range`](replace-range.md).
- Open when only the leftmost or rightmost occurrence of a pattern should change. [`String`: replacing one match in place with `replace_first` and `replace_last`](replace-first-and-replace-last.md).
- Open when a `&String` is passed to `find` or another method that takes a search pattern. [`&String` as a `Pattern`](impl-pattern.md).
- Open when a bound or comparison needs `String` to implement a trait such as `Index`, `AsRef<[u8]>`, `PartialEq<str>` or `fmt::Write`. [Traits implemented by `String`: operators, conversions, comparison and formatting](implemented-traits.md).
- Open when `collect` or `extend` should build a string from chars, string slices, boxed or clone-on-write strings. [Traits implemented by `String`: `FromIterator` and `Extend`](implemented-iterator-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
