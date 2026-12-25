# String literal expressions

r[expr.literal.string]

r[expr.literal.string.intro]
A string literal expression consists of a single [STRING_LITERAL](../../../lexical-structure/literals/character-and-string-literals.md) or [RAW_STRING_LITERAL](../../../lexical-structure/literals/raw-string-literals.md) token.

r[expr.literal.string.type]
The expression's type is a shared reference (with `static` lifetime) to the primitive [`str`](../../../type-system/types/string-slice-type.md) type. That is, the type is `&'static str`.

r[expr.literal.string.no-suffix]
The token must not have a suffix.

r[expr.literal.string.literal-content]
The token's _literal content_ is the sequence of characters following the first `U+0022` (`"`) and preceding the last `U+0022` (`"`) in the string representation of the token.

r[expr.literal.string.represented]
The literal expression's _represented string_ is a sequence of characters derived from the literal content as follows:

r[expr.literal.string.escape]

* If the token is a [STRING_LITERAL](../../../lexical-structure/literals/character-and-string-literals.md), each escape sequence of any of the following forms occurring in the literal content is replaced by the escape sequence's escaped value.
    * [Simple escapes](escapes.md#simple-escapes)
    * [7-bit escapes](escapes.md#7-bit-escapes)
    * [Unicode escapes](escapes.md#unicode-escapes)
    * [String continuation escapes](escapes.md#string-continuation-escapes)

  These replacements take place in left-to-right order. For example, the token `"\\x41"` is converted to the characters `\` `x` `4` `1`.

r[expr.literal.string.raw]

* If the token is a [RAW_STRING_LITERAL](../../../lexical-structure/literals/raw-string-literals.md), the represented string is identical to the literal content.

r[expr.literal.string.result]
The expression's value is a reference to a statically allocated [`str`](../../../type-system/types/string-slice-type.md) containing the UTF-8 encoding of the represented string.

Examples of string literal expressions:

```rust
"foo"; r"foo";                     // foo
"\"foo\""; r#""foo""#;             // "foo"

"foo #\"# bar";
r##"foo #"# bar"##;                // foo #"# bar

"\x52"; "R"; r"R";                 // R
"\\x52"; r"\x52";                  // \x52
```

Source: [`literal-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/literal-expr.html#string-literal-expressions).
