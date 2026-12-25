# Tokens: the kinds of tokens

r[lex.token]

r[lex.token.syntax]

```grammar,lexer
Token ->
      RESERVED_TOKEN
    | RAW_IDENTIFIER
    | CHAR_LITERAL
    | STRING_LITERAL
    | RAW_STRING_LITERAL
    | BYTE_LITERAL
    | BYTE_STRING_LITERAL
    | RAW_BYTE_STRING_LITERAL
    | C_STRING_LITERAL
    | RAW_C_STRING_LITERAL
    | FLOAT_LITERAL
    | INTEGER_LITERAL
    | LIFETIME_TOKEN
    | PUNCTUATION
    | IDENTIFIER_OR_KEYWORD
```

r[lex.token.intro]
Tokens are primitive productions in the grammar defined by regular (non-recursive) languages.  Rust source input can be broken down into the following kinds of tokens:

* [Keywords](strict-keywords.md)
* [Identifiers](identifiers.md)
* [Literals](literals/character-and-string-forms.md#literals)
* [Lifetimes](lifetimes-and-loop-labels.md#lifetimes-and-loop-labels)
* [Punctuation](punctuation-and-delimiters.md#punctuation)
* [Delimiters](punctuation-and-delimiters.md#delimiters)

Within this documentation's grammar, "simple" tokens are given in [string table production](../notation.md#string-table-productions) form, and appear in `monospace` font.

Source: [`tokens`](https://doc.rust-lang.org/1.100.1/reference/tokens.html).
