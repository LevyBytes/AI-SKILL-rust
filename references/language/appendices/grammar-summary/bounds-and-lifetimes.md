# Grammar summary: miscellaneous rules for bounds and lifetimes

The following is a summary of the grammar production rules. For details on the syntax of this grammar, see *[notation.grammar.syntax](../../notation.md)*.

## Miscellaneous summary

```grammar,miscellaneous
Bounds -> Bound ( `+` Bound )* `+`?

Bound -> Lifetime | TraitBound | UseBound

TraitBound ->
      ( `?` | ForLifetimes )? TypePath
    | `(` ( `?` | ForLifetimes )? TypePath `)`

LifetimeBounds -> ( Lifetime `+` )* Lifetime?

Lifetime ->
      LIFETIME_OR_LABEL
    | `'static`
    | `'_`

UseBound -> `use` UseBoundGenericArgs

UseBoundGenericArgs ->
      `<` `>`
    | `<` ( UseBoundGenericArg `,`)* UseBoundGenericArg `,`? `>`

UseBoundGenericArg ->
      Lifetime
    | IDENTIFIER
    | `Self`
```

```grammar,miscellaneous
ForLifetimes -> `for` GenericParams
```

Source: [`grammar`](https://doc.rust-lang.org/1.100.1/reference/grammar.html).
