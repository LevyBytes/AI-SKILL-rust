# Literal tokens

- Open when comparing all quoted forms and their escapes in one table. [Literals: examples of characters, strings and escapes](character-and-string-forms.md).
- Open when a literal carries a type suffix such as `u8` or `f64`, or when a macro receives an unknown one. [Literals: numbers, number literals and suffixes](number-forms-and-suffixes.md).
- Open when writing `'x'` or `"text"` with line breaks, `\u{...}` or other escapes. [Character and string literals: character literals, string literals and character escapes](character-and-string-literals.md).
- Open when text contains many backslashes or quotes and `r#"..."#` avoids escaping them. [Raw string literals](raw-string-literals.md).
- Open when writing `b'x'` or `b"..."` and non-ASCII characters or line endings are in question. [Byte and byte string literals: byte literals, byte string literals](byte-and-byte-string-literals.md).
- Open when `br#"..."#` should hold ASCII data without escapes. [Raw byte string literals](raw-byte-string-literals.md).
- Open when writing `c"..."` for a foreign function and the implicit NUL byte or the encoding matters. [C string and raw C string literals: `c"..."`](c-string-literals.md).
- Open when `cr#"..."#` should pass backslashes or quotes to a foreign function. [Raw C string literals, with examples for C string and raw C string literals](raw-c-string-literals.md).
- Open when writing decimal, hexadecimal, octal or binary numbers with `_` separators. [Integer literals](integer-literals.md).
- Open when the compiler rejects a number such as `0b0102`, `0x80.0` or `0b` outright. [Invalid integer literals](invalid-integer-literals.md).
- Open when a macro builds `t.0`, or a field number with a suffix or leading zero is refused. [Tuple index](tuple-index.md).
- Open when writing `2.`, `0.1f32` or `12E+99_f64`, or when a number that ends in a period should take a suffix. [Floating-point literals](floating-point-literals.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
