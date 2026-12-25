# Reserved keywords

r[lex.keywords.reserved]

r[lex.keywords.reserved.intro]
Reserved keywords aren't used yet, but they are reserved for future use. They have the same restrictions as strict keywords. The reasoning behind this is to make current programs forward compatible with future versions of Rust by forbidding them to use these keywords.

r[lex.keywords.reserved.syntax]

```grammar,lexer
@root RESERVED_KEYWORDS ->
      `abstract`
    | `become`
    | `box`
    | `do`
    | `final`
    | `gen`
    | `macro`
    | `override`
    | `priv`
    | `try`
    | `typeof`
    | `unsized`
    | `virtual`
    | `yield`
```

r[lex.keywords.reserved.edition2018]

> [!EDITION-2018]
> The `try` keyword was added as a reserved keyword in the 2018 edition.

r[lex.keywords.reserved.edition2024]

> [!EDITION-2024]
> The `gen` keyword was added as a reserved keyword in the 2024 edition.

Source: [`keywords`](https://doc.rust-lang.org/1.100.1/reference/keywords.html#reserved-keywords).
