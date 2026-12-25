# `std::char` module: iterator types, errors and deprecated functions

- Open when choosing what to use from `std::char`: utilities for the `char` primitive type. [`std::char` module](char-module.md).
- Open when handling a failed conversion from `u32` to `char`, or from `char` to a smaller integer, and telling the two similar names apart. [`std::char::CharTryFromError` and `TryFromCharError` structs](char-try-from-error-and-try-from-char-error.md).
- Open when working with `ParseCharError`, an error which can be returned when parsing a char. [`std::char::ParseCharError` struct](parse-char-error-struct.md).
- Open when decoding 16-bit units lazily, or reading the unpaired surrogate out of the error. [`std::char::decode_utf16` function with `DecodeUtf16` and `DecodeUtf16Error`](decode-utf16-and-decode-utf16-error.md).
- Open when naming, storing or printing the iterator that an escaping method of `char` returns. [`std::char::EscapeUnicode`, `EscapeDefault` and `EscapeDebug` structs](escape-unicode-escape-default-and-escape-debug.md).
- Open when naming, storing or printing the iterator that a case mapping of `char` returns. [`std::char::ToUppercase`, `ToTitlecase` and `ToLowercase` structs](to-uppercase-to-titlecase-and-to-lowercase-structs.md).
- Open when working with `ToCasefold`, which returns an iterator that yields the case-folded equivalent of a `char`. [`std::char::ToCasefold` struct](to-casefold-struct.md).
- Open when working with `CharCase`, the case of a cased character, as returned by `char::case`. [`std::char::CharCase` enum](char-case-enum.md).
- Open when old code builds a character through the module and should move to the methods on `char`. [`std::char`: deprecated functions `from_u32`, `from_u32_unchecked` and `from_digit`](from-u32-from-u32-unchecked-and-from-digit.md).
- Open when old code reads a constant from the module and should move to the associated one on `char`. [`std::char`: deprecated constants `MAX`, `REPLACEMENT_CHARACTER` and `UNICODE_VERSION`](max-replacement-character-and-unicode-version.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
