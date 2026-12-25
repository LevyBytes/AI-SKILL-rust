# Character literal expressions

r[expr.literal.char]

r[expr.literal.char.intro]
A character literal expression consists of a single [CHAR_LITERAL](../../../lexical-structure/literals/character-and-string-literals.md) token.

r[expr.literal.char.type]
The expression's type is the primitive [`char`](../../../type-system/types/character-type.md) type.

r[expr.literal.char.no-suffix]
The token must not have a suffix.

r[expr.literal.char.literal-content]
The token's _literal content_ is the sequence of characters following the first `U+0027` (`'`) and preceding the last `U+0027` (`'`) in the string representation of the token.

r[expr.literal.char.represented]
The literal expression's _represented character_ is derived from the literal content as follows:

r[expr.literal.char.escape]

* If the literal content is one of the following forms of escape sequence, the represented character is the escape sequence's escaped value:
    * [Simple escapes](escapes.md#simple-escapes)
    * [7-bit escapes](escapes.md#7-bit-escapes)
    * [Unicode escapes](escapes.md#unicode-escapes)

r[expr.literal.char.single]

* Otherwise the represented character is the single character that makes up the literal content.

r[expr.literal.char.result]
The expression's value is the [`char`](../../../type-system/types/character-type.md) corresponding to the represented character's [Unicode scalar value](http://www.unicode.org/glossary/#unicode_scalar_value).

> [!NOTE]
> The permitted forms of a [CHAR_LITERAL](../../../lexical-structure/literals/character-and-string-literals.md) token ensure that these rules always produce a single character.

Examples of character literal expressions:

```rust
'R';                               // R
'\'';                              // '
'\x52';                            // R
'\u{00E6}';                        // LATIN SMALL LETTER AE (U+00E6)
```

Source: [`literal-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/literal-expr.html#character-literal-expressions).
