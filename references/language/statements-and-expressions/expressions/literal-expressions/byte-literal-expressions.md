# Byte literal expressions

r[expr.literal.byte-char]

r[expr.literal.byte-char.intro]
A byte literal expression consists of a single [BYTE_LITERAL](../../../lexical-structure/literals/byte-and-byte-string-literals.md) token.

r[expr.literal.byte-char.literal]
The expression's type is the primitive [`u8`](../../../type-system/types/numeric-types.md) type.

r[expr.literal.byte-char.no-suffix]
The token must not have a suffix.

r[expr.literal.byte-char.literal-content]
The token's _literal content_ is the sequence of characters following the first `U+0027` (`'`) and preceding the last `U+0027` (`'`) in the string representation of the token.

r[expr.literal.byte-char.represented]
The literal expression's _represented character_ is derived from the literal content as follows:

r[expr.literal.byte-char.escape]

* If the literal content is one of the following forms of escape sequence, the represented character is the escape sequence's escaped value:
    * [Simple escapes](escapes.md#simple-escapes)
    * [8-bit escapes](escapes.md#8-bit-escapes)

r[expr.literal.byte-char.single]

* Otherwise the represented character is the single character that makes up the literal content.

r[expr.literal.byte-char.result]
The expression's value is the represented character's [Unicode scalar value](http://www.unicode.org/glossary/#unicode_scalar_value).

> [!NOTE]
> The permitted forms of a [BYTE_LITERAL](../../../lexical-structure/literals/byte-and-byte-string-literals.md) token ensure that these rules always produce a single character, whose Unicode scalar value is in the range of [`u8`](../../../type-system/types/numeric-types.md).

Examples of byte literal expressions:

```rust
b'R';                              // 82
b'\'';                             // 39
b'\x52';                           // 82
b'\xA0';                           // 160
```

Source: [`literal-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/literal-expr.html#byte-literal-expressions).
