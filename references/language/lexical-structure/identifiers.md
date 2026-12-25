# Identifiers: allowed characters, normalization and raw identifiers

r[ident]

r[ident.syntax]

```grammar,lexer
IDENTIFIER_OR_KEYWORD -> ( XID_Start | `_` ) XID_Continue*

XID_Start -> <`XID_Start` defined by Unicode>

XID_Continue -> <`XID_Continue` defined by Unicode>

RAW_IDENTIFIER -> `r#` IDENTIFIER_OR_KEYWORD

NON_KEYWORD_IDENTIFIER -> IDENTIFIER_OR_KEYWORD _except a [strict][lex.keywords.strict] or [reserved][lex.keywords.reserved] keyword_

IDENTIFIER -> NON_KEYWORD_IDENTIFIER | RAW_IDENTIFIER

RESERVED_RAW_IDENTIFIER ->
    `r#` (`_` | `crate` | `self` | `Self` | `super`) !XID_Continue
```

r[ident.unicode]
Identifiers follow the specification in [Unicode Standard Annex #31](https://www.unicode.org/reports/tr31/tr31-43.html) for Unicode version 17.0, with the additions described below. Some examples of identifiers:

* `foo`
* `_identifier`
* `r#true`
* `Москва`
* `東京`

r[ident.profile]
The profile used from UAX #31 is:

* Start := [`XID_Start`](http://unicode.org/cldr/utility/list-unicodeset.jsp?a=%5B%3AXID_Start%3A%5D&abb=on&g=&i=), plus the underscore character (U+005F)
* Continue := [`XID_Continue`](http://unicode.org/cldr/utility/list-unicodeset.jsp?a=%5B%3AXID_Continue%3A%5D&abb=on&g=&i=)
* Medial := empty

> [!NOTE]
> Identifiers starting with an underscore are typically used to indicate an identifier that is intentionally unused, and will silence the unused warning in `rustc`.

r[ident.keyword]
Identifiers may not be a [strict](strict-keywords.md#strict-keywords) or [reserved](reserved-keywords.md#reserved-keywords) keyword without the `r#` prefix described below in [raw identifiers](#raw-identifiers).

r[ident.zero-width-chars]
Zero width non-joiner (ZWNJ U+200C) and zero width joiner (ZWJ U+200D) characters are not allowed in identifiers.

r[ident.ascii-limitations]
Identifiers are restricted to the ASCII subset of [`XID_Start`](http://unicode.org/cldr/utility/list-unicodeset.jsp?a=%5B%3AXID_Start%3A%5D&abb=on&g=&i=) and [`XID_Continue`](http://unicode.org/cldr/utility/list-unicodeset.jsp?a=%5B%3AXID_Continue%3A%5D&abb=on&g=&i=) in the following situations:

* [`extern crate`](../items/extern-crate-and-no-link.md) declarations (except the [AsClause](../items/extern-crate-and-no-link.md) identifier)
* External crate names referenced in a [path](../names/paths/simple-paths.md)
* [Module](../items/modules.md) names loaded from the filesystem without a [`path` attribute](../items/module-files-and-the-path-attribute.md#the-path-attribute)
* [`no_mangle`](../application-binary-interface/the-no-mangle-attribute.md) attributed items
* Item names in [external blocks](../items/external-blocks/external-blocks.md)

## Normalization

r[ident.normalization]

Identifiers are normalized using Normalization Form C (NFC) as defined in [Unicode Standard Annex #15](https://www.unicode.org/reports/tr15/tr15-57.html). Two identifiers are equal if their NFC forms are equal.

[Procedural](../macros/procedural-macros.md) and [declarative](../macros/macros-and-macro-rules-syntax.md) macros receive normalized identifiers in their input.

## Raw identifiers

r[ident.raw]

r[ident.raw.intro]
A raw identifier is like a normal identifier, but prefixed by `r#`. (Note that the `r#` prefix is not included as part of the actual identifier.)

r[ident.raw.allowed]
Unlike a normal identifier, a raw identifier may be any strict or reserved keyword except the ones listed above for `RAW_IDENTIFIER`.

r[ident.raw.reserved]
It is an error to use the RESERVED_RAW_IDENTIFIER token.

Source: [`identifiers`](https://doc.rust-lang.org/1.100.1/reference/identifiers.html).
