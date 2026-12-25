# Escapes in literal expressions

r[expr.literal.escape]

r[expr.literal.escape.intro]
The descriptions of textual literal expressions below make use of several forms of _escape_.

r[expr.literal.escape.sequence]
Each form of escape is characterised by:

 * an _escape sequence_: a sequence of characters, which always begins with `U+005C` (`\`)
 * an _escaped value_: either a single character or an empty sequence of characters

In the definitions of escapes below:

 * An _octal digit_ is any of the characters in the range \[`0`-`7`].
 * A _hexadecimal digit_ is any of the characters in the ranges \[`0`-`9`], \[`a`-`f`], or \[`A`-`F`].

## Simple escapes

r[expr.literal.escape.simple]

Each sequence of characters occurring in the first column of the following table is an escape sequence.

In each case, the escaped value is the character given in the corresponding entry in the second column.

| Escape sequence | Escaped value            |
|-----------------|--------------------------|
| `\0`            | U+0000 (NUL)             |
| `\t`            | U+0009 (HT)              |
| `\n`            | U+000A (LF)              |
| `\r`            | U+000D (CR)              |
| `\"`            | U+0022 (QUOTATION MARK)  |
| `\'`            | U+0027 (APOSTROPHE)      |
| `\\`            | U+005C (REVERSE SOLIDUS) |

## 8-bit escapes

r[expr.literal.escape.hex-octet]

The escape sequence consists of `\x` followed by two hexadecimal digits.

The escaped value is the character whose [Unicode scalar value](http://www.unicode.org/glossary/#unicode_scalar_value) is the result of interpreting the final two characters in the escape sequence as a hexadecimal integer, as if by [`u8::from_str_radix`](../../../../core/primitive-types/integer-types/parsing-and-formatting/from-str-radix.md#from_str_radix) with radix 16.

> [!NOTE]
> The escaped value therefore has a [Unicode scalar value](http://www.unicode.org/glossary/#unicode_scalar_value) in the range of [`u8`](../../../type-system/types/numeric-types.md).

## 7-bit escapes

r[expr.literal.escape.hex-ascii]

The escape sequence consists of `\x` followed by an octal digit then a hexadecimal digit.

The escaped value is the character whose [Unicode scalar value](http://www.unicode.org/glossary/#unicode_scalar_value) is the result of interpreting the final two characters in the escape sequence as a hexadecimal integer, as if by [`u8::from_str_radix`](../../../../core/primitive-types/integer-types/parsing-and-formatting/from-str-radix.md#from_str_radix) with radix 16.

## Unicode escapes

r[expr.literal.escape.unicode]

The escape sequence consists of `\u{`, followed by a sequence of characters each of which is a hexadecimal digit or `_`, followed by `}`.

The escaped value is the character whose [Unicode scalar value](http://www.unicode.org/glossary/#unicode_scalar_value) is the result of interpreting the hexadecimal digits contained in the escape sequence as a hexadecimal integer, as if by [`u32::from_str_radix`](../../../../core/primitive-types/integer-types/parsing-and-formatting/from-str-radix.md#from_str_radix) with radix 16.

> [!NOTE]
> The permitted forms of a [CHAR_LITERAL](../../../lexical-structure/literals/character-and-string-literals.md) or [STRING_LITERAL](../../../lexical-structure/literals/character-and-string-literals.md) token ensure that there is such a character.

## String continuation escapes

r[expr.literal.continuation]

The escape sequence consists of `\` followed immediately by `U+000A` (LF), and all following whitespace characters before the next non-whitespace character. For this purpose, the whitespace characters are `U+0009` (HT), `U+000A` (LF), `U+000D` (CR), and `U+0020` (SPACE).

The escaped value is an empty sequence of characters.

> [!NOTE]
> The effect of this form of escape is that a string continuation skips following whitespace, including additional newlines. Thus `a`, `b` and `c` are equal:
>
> ```rust
> let a = "foobar";
> let b = "foo\
>          bar";
> let c = "foo\
>
>      bar";
>
> assert_eq!(a, b);
> assert_eq!(b, c);
> ```
>
> Skipping additional newlines (as in example c) is potentially confusing and unexpected. This behavior may be adjusted in the future. Until a decision is made, it is recommended to avoid relying on skipping multiple newlines with line continuations. See [this issue](https://github.com/rust-lang/reference/pull/1042) for more information.

Source: [`literal-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/literal-expr.html#escapes).
