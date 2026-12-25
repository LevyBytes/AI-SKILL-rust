# `String`: construction

- Open when text starts empty and should not allocate until something is added. [`String`: creating an empty string with `new` and `Default`](new-and-default.md).
- Open when the length in bytes is known up front, or a failed allocation should return an error. [`String`: preallocating with `with_capacity` and `try_with_capacity`](with-capacity-and-try-with-capacity.md).
- Open when a `Vec<u8>` should become a string, with a check for valid UTF-8 or a promise that it is valid. [`String`: owned bytes as text with `from_utf8` and `from_utf8_unchecked`](from-utf8-and-from-utf8-unchecked.md).
- Open when bytes from outside may hold invalid UTF-8 and `U+FFFD` may stand in for it. [`String`: tolerant decoding with `from_utf8_lossy` and `from_utf8_lossy_owned`](from-utf8-lossy-and-from-utf8-lossy-owned.md).
- Open when `u16` units in the machine's byte order should become a string, and bad data should be an error or be replaced. [`String`: native-endian UTF-16 with `from_utf16` and `from_utf16_lossy`](from-utf16-and-from-utf16-lossy.md).
- Open when a file or message holds UTF-16LE bytes, and bad data should be an error or be replaced. [`String`: little-endian UTF-16 bytes with `from_utf16le` and `from_utf16le_lossy`](from-utf16le-and-from-utf16le-lossy.md).
- Open when a file or message holds UTF-16BE bytes, and bad data should be an error or be replaced. [`String`: big-endian UTF-16 bytes with `from_utf16be` and `from_utf16be_lossy`](from-utf16be-and-from-utf16be-lossy.md).
- Open when a string takes over another string's contents and may reuse its own allocation. [`String`: overwriting with `clone_from`](impl-clone.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
