# C string literal expressions

r[expr.literal.c-string]

r[expr.literal.c-string.intro]
A C string literal expression consists of a single [C_STRING_LITERAL](../../../lexical-structure/literals/c-string-literals.md) or [RAW_C_STRING_LITERAL](../../../lexical-structure/literals/raw-c-string-literals.md) token.

r[expr.literal.c-string.type]
The expression's type is a shared reference (with `static` lifetime) to the standard library [CStr](../../../../core/ffi/cstr-struct/cstr-struct.md) type. That is, the type is `&'static core::ffi::CStr`.

r[expr.literal.c-string.no-suffix]
The token must not have a suffix.

r[expr.literal.c-string.literal-content]
The token's _literal content_ is the sequence of characters following the first `"` and preceding the last `"` in the string representation of the token.

r[expr.literal.c-string.represented]
The literal expression's _represented bytes_ are a sequence of bytes derived from the literal content as follows:

r[expr.literal.c-string.escape]

* If the token is a [C_STRING_LITERAL](../../../lexical-structure/literals/c-string-literals.md), the literal content is treated as a sequence of items, each of which is either a single Unicode character other than `\` or an [escape](escapes.md). The sequence of items is converted to a sequence of bytes as follows:
  * Each single Unicode character contributes its UTF-8 representation.
  * Each [simple escape](escapes.md#simple-escapes) contributes the [Unicode scalar value](http://www.unicode.org/glossary/#unicode_scalar_value) of its escaped value.
  * Each [8-bit escape](escapes.md#8-bit-escapes) contributes a single byte containing the [Unicode scalar value](http://www.unicode.org/glossary/#unicode_scalar_value) of its escaped value.
  * Each [unicode escape](escapes.md#unicode-escapes) contributes the UTF-8 representation of its escaped value.
  * Each [string continuation escape](escapes.md#string-continuation-escapes) contributes no bytes.

r[expr.literal.c-string.raw]

* If the token is a [RAW_C_STRING_LITERAL](../../../lexical-structure/literals/raw-c-string-literals.md), the represented bytes are the UTF-8 encoding of the literal content.

> [!NOTE]
> The permitted forms of [C_STRING_LITERAL](../../../lexical-structure/literals/c-string-literals.md) and [RAW_C_STRING_LITERAL](../../../lexical-structure/literals/raw-c-string-literals.md) tokens ensure that the represented bytes never include a null byte.

r[expr.literal.c-string.result]
The expression's value is a reference to a statically allocated [CStr](../../../../core/ffi/cstr-struct/cstr-struct.md) whose array of bytes contains the represented bytes followed by a null byte.

Examples of C string literal expressions:

```rust
c"foo"; cr"foo";                     // foo
c"\"foo\""; cr#""foo""#;             // "foo"

c"foo #\"# bar";
cr##"foo #"# bar"##;                 // foo #"# bar

c"\x52"; c"R"; cr"R";                // R
c"\\x52"; cr"\x52";                  // \x52

c"æ";                                // LATIN SMALL LETTER AE (U+00E6)
c"\u{00E6}";                         // LATIN SMALL LETTER AE (U+00E6)
c"\xC3\xA6";                         // LATIN SMALL LETTER AE (U+00E6)

c"\xE6".to_bytes();                  // [230]
c"\u{00E6}".to_bytes();              // [195, 166]
```

Source: [`literal-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/literal-expr.html#c-string-literal-expressions).
