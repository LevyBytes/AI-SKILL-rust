# Primitive type `str`: string slices

- Open when taking a part of a string by byte index, dividing it in two, or finding an index that does not cut a character. [`str`: subslices and character boundaries](slicing/INDEX.md).
- Open when a loop walks through text one character, byte or line at a time. [`str`: iterating over characters, bytes and lines](iterating/INDEX.md).
- Open when testing for a substring, finding its position, or visiting every match of a character, string or closure. [`str`: searching and matching patterns](searching/INDEX.md).
- Open when cutting a string at whitespace, a delimiter or any pattern into parts. [`str`: splitting text](splitting/INDEX.md).
- Open when removing whitespace, repeated characters, a prefix or a suffix from the ends of a string. [`str`: trimming and removing prefixes](trimming/INDEX.md).
- Open when testing text for ASCII, comparing it without regard to case, or changing case in place. [`str`: ASCII and letter case](ascii-and-case/INDEX.md).
- Open when printing text with special characters shown as escape sequences. [`str`: escaping for output](escaping/INDEX.md).
- Open when converting between a string slice and bytes, checking UTF-8, or passing the text to an API that wants a pointer or UTF-16. [`str`: UTF-8 bytes, pointers and UTF-16](utf8-and-bytes/INDEX.md).
- Open when asking what a `&str` consists of, what `&'static str` means, or what happens when it holds bytes that are not UTF-8. [Primitive type `str`: literals, representation and the UTF-8 invariant](str-type.md).
- Open when asking why the length of a string is counted in bytes and not in characters. [`str`: `len` and `is_empty`](len-and-is-empty.md).
- Open when turning text into a number or any type with `FromStr`, or fixing an error that asks for type annotations. [`str`: `parse`](parse.md).
- Open when overwriting part of a string in place with another of the same byte length. [`str`: `copy_from_str`](copy-from-str.md).
- Open when getting a `&str` out of a container such as `Box<str>` or `Arc<str>`. [`str`: `as_str`](as-str.md).
- Open when sorting or comparing strings and asking why the byte order is not alphabetical. [`str`: `Ord` and `PartialOrd`](impl-ord-and-partial-ord.md).
- Open when a field or a generic function needs an empty string slice. [`str`: `Default` for `&str` and `&mut str`](impl-default.md).
- Open when a bound needs `AsRef`, `Hash`, `PartialEq`, `Display` or `Index` for a string slice. [Traits implemented by `str`: indexing, conversion, comparison and formatting](conversion-comparison-and-formatting-impls.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
