# Primitive type `char`

- Open when classifying a character in any script: letter, number, whitespace, control, private-use or unassigned. [`char`: Unicode properties](unicode-properties/INDEX.md).
- Open when testing the case of a character, mapping it to uppercase, titlecase or lowercase, or folding it for comparison. [`char`: letter case in Unicode](letter-case/INDEX.md).
- Open when a character should be tested or changed by ASCII rules only: letters, digits, punctuation, whitespace, control characters and case. [`char`: ASCII tests and case changes](ascii/INDEX.md).
- Open when converting between a character and its code point, a byte, or the value of a digit. [`char`: conversion from and to integers and digits](integers-and-digits/INDEX.md).
- Open when encoding a character into bytes or 16-bit units, computing the encoded length, or decoding UTF-16. [`char`: UTF-8 and UTF-16 encoding](utf8-and-utf16/INDEX.md).
- Open when printing a character as an escape sequence. [`char`: escaping for output](escaping/INDEX.md).
- Open when asking what one `char` stands for, or where its methods and its module are documented. [Primitive type `char`: a Unicode scalar value](char-type.md).
- Open when asking which code points a `char` may hold, why a surrogate is undefined behavior, or whether it can be passed as a `u32`. [Primitive type `char`: valid values and layout](validity-and-layout.md).
- Open when asking why a `char` takes four bytes, or why one visible character does not always fit into one. [Primitive type `char`: representation in memory](representation.md).
- Open when iterating over all characters, or testing the limits of the valid code point range. [`char`: `MIN` and `MAX`](min-and-max.md).
- Open when a generic or derived default gives a `char` its starting value. [`char`: `Default` is `'\0'`](impl-default.md).
- Open when passing one character to `find`, `split` or another string method. [`char`: `Pattern` for searching strings](impl-pattern.md).
- Open when a bound or conversion depends on which traits `char` implements. [Traits implemented by `char`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
