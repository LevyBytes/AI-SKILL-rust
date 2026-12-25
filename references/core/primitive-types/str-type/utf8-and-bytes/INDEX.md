# `str`: UTF-8 bytes, pointers and UTF-16

- Open when checking received bytes and borrowing them as text, or handling the error for invalid UTF-8. [`str`: `from_utf8`](from-utf8.md).
- Open when checking a mutable byte buffer and changing it in place as text. [`str`: `from_utf8_mut`](from-utf8-mut.md).
- Open when unsafe code treats bytes as text without a check because they are already known to be UTF-8. [`str`: `from_utf8_unchecked` and `from_utf8_unchecked_mut`](from-utf8-unchecked-and-from-utf8-unchecked-mut.md).
- Open when reading the UTF-8 bytes of a string, or changing them in place in unsafe code. [`str`: `as_bytes` and `as_bytes_mut`](as-bytes-and-as-bytes-mut.md).
- Open when passing the first byte of a text to unsafe code or C, or asking whether the pointer may be written through. [`str`: `as_ptr` and `as_mut_ptr`](as-ptr-and-as-mut-ptr.md).
- Open when passing text to an interface that expects 16-bit units. [`str`: `encode_utf16`](encode-utf16.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
