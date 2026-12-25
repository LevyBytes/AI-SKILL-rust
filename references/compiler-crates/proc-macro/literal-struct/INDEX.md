# `proc_macro::Literal` struct, with its methods and its trait implementations

- Open when working with `Literal`, a literal string (`"hello"`), byte string (`b"hello"`), C string (`c"hello"`), character (`'a'`), byte character (`b'a'`), an integer or floating point number with or. [`proc_macro::Literal` struct](literal-struct.md).
- Open when generated code needs an unsigned number that carries its type, such as `1u32`. [`Literal`: `u8_suffixed`, `u16_suffixed`, `u32_suffixed` and `u64_suffixed`](suffixed-unsigned-integer-literals.md).
- Open when generated code needs a 128-bit number that carries its type. [`Literal`: `u128_suffixed` and `i128_suffixed`](suffixed-128-bit-integer-literals.md).
- Open when generated code needs an index, length or offset that carries its type, such as `4usize`. [`Literal`: `usize_suffixed` and `isize_suffixed`](suffixed-pointer-sized-integer-literals.md).
- Open when generated code needs a signed number that carries its type, such as `1i32`, including negative values. [`Literal`: `i8_suffixed`, `i16_suffixed`, `i32_suffixed` and `i64_suffixed`](suffixed-signed-integer-literals.md).
- Open when generated code needs an unsigned number whose type the compiler should infer. [`Literal`: `u8_unsuffixed`, `u16_unsuffixed`, `u32_unsuffixed` and `u64_unsuffixed`](unsuffixed-unsigned-integer-literals.md).
- Open when a 128-bit value should appear in generated code without a type suffix. [`Literal`: `u128_unsuffixed` and `i128_unsuffixed`](unsuffixed-128-bit-integer-literals.md).
- Open when an index, length or offset should appear in generated code without a type suffix. [`Literal`: `usize_unsuffixed` and `isize_unsuffixed`](unsuffixed-pointer-sized-integer-literals.md).
- Open when generated code needs a signed number whose type the compiler should infer, including negative values. [`Literal`: `i8_unsuffixed`, `i16_unsuffixed`, `i32_unsuffixed` and `i64_unsuffixed`](unsuffixed-signed-integer-literals.md).
- Open when generated code needs a floating-point number, or creating one panics for infinity or NaN. [`Literal`: `f32_suffixed`, `f32_unsuffixed`, `f64_suffixed` and `f64_unsuffixed`](float-literals.md).
- Open when generated code needs quoted text, a single character, raw bytes or a NUL-terminated string. [`Literal`: `string`, `character`, `byte_character`, `byte_string` and `c_string`](string-character-and-byte-literals.md).
- Open when an error should point at a literal or at a range of bytes inside it. [`Literal`: `span`, `set_span` and `subspan`](span-set-span-and-subspan.md).
- Open when a macro reads the text of a string, character or byte argument with its escapes resolved. [`Literal`: `str_value`, `character_value`, `byte_character_value`, `byte_str_value` and `cstr_value`](string-character-and-byte-values.md).
- Open when a macro reads a non-negative number from its input. [`Literal`: `u8_value`, `u16_value`, `u32_value`, `u64_value` and `u128_value`](unsigned-integer-values.md).
- Open when a macro reads a number from its input into a signed type. [`Literal`: `i8_value`, `i16_value`, `i32_value`, `i64_value` and `i128_value`](signed-integer-values.md).
- Open when a macro reads a floating-point number from its input. [`Literal`: `f16_value`, `f32_value` and `f64_value`](float-values.md).
- Open when parsing a literal out of a string or printing it back as source text. [`Literal`: conversion from and to text with `FromStr` and `Display`](impl-from-str-and-display.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
