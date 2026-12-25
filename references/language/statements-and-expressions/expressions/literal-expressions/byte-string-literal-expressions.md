# Byte string literal expressions

r[expr.literal.byte-string]

r[expr.literal.byte-string.intro]
A byte string literal expression consists of a single [BYTE_STRING_LITERAL](../../../lexical-structure/literals/byte-and-byte-string-literals.md) or [RAW_BYTE_STRING_LITERAL](../../../lexical-structure/literals/raw-byte-string-literals.md) token.

r[expr.literal.byte-string.type]
The expression's type is a shared reference (with `static` lifetime) to an array whose element type is [`u8`](../../../type-system/types/numeric-types.md). That is, the type is `&'static [u8; N]`, where `N` is the number of bytes in the represented string described below.

r[expr.literal.byte-string.no-suffix]
The token must not have a suffix.

r[expr.literal.byte-string.literal-content]
The token's _literal content_ is the sequence of characters following the first `U+0022` (`"`) and preceding the last `U+0022` (`"`) in the string representation of the token.

r[expr.literal.byte-string.represented]
The literal expression's _represented string_ is a sequence of characters derived from the literal content as follows:

r[expr.literal.byte-string.escape]

* If the token is a [BYTE_STRING_LITERAL](../../../lexical-structure/literals/byte-and-byte-string-literals.md), each escape sequence of any of the following forms occurring in the literal content is replaced by the escape sequence's escaped value.
    * [Simple escapes](escapes.md#simple-escapes)
    * [8-bit escapes](escapes.md#8-bit-escapes)
    * [String continuation escapes](escapes.md#string-continuation-escapes)

  These replacements take place in left-to-right order. For example, the token `b"\\x41"` is converted to the characters `\` `x` `4` `1`.

r[expr.literal.byte-string.raw]

* If the token is a [RAW_BYTE_STRING_LITERAL](../../../lexical-structure/literals/raw-byte-string-literals.md), the represented string is identical to the literal content.

r[expr.literal.byte-string.result]
The expression's value is a reference to a statically allocated array containing the [Unicode scalar values](http://www.unicode.org/glossary/#unicode_scalar_value) of the characters in the represented string, in the same order.

> [!NOTE]
> The permitted forms of [BYTE_STRING_LITERAL](../../../lexical-structure/literals/byte-and-byte-string-literals.md) and [RAW_BYTE_STRING_LITERAL](../../../lexical-structure/literals/raw-byte-string-literals.md) tokens ensure that these rules always produce array element values in the range of [`u8`](../../../type-system/types/numeric-types.md).

Examples of byte string literal expressions:

```rust
b"foo"; br"foo";                     // foo
b"\"foo\""; br#""foo""#;             // "foo"

b"foo #\"# bar";
br##"foo #"# bar"##;                 // foo #"# bar

b"\x52"; b"R"; br"R";                // R
b"\\x52"; br"\x52";                  // \x52
```

Source: [`literal-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/literal-expr.html#byte-string-literal-expressions).
