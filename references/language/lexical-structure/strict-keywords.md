# Keywords: strict keywords

## Keywords

r[lex.keywords]

r[lex.keywords.intro]
Rust divides keywords into three categories:

* [strict](#strict-keywords)
* [reserved](reserved-keywords.md#reserved-keywords)
* [weak](weak-keywords.md#weak-keywords)

## Strict keywords

r[lex.keywords.strict]

r[lex.keywords.strict.intro]
Strict keywords can only be used in their correct contexts. They cannot be used as the names of:

* [Items](../items/items.md)
* [Variables](../memory-allocation-and-variables.md) and function parameters
* Fields and [variants](../items/enumerations/enum-syntax-and-constructors.md)
* [Type parameters](../type-system/types/type-parameters.md)
* Lifetime parameters or [loop labels](../statements-and-expressions/expressions/loop-expressions/loop-labels.md#loop-labels)
* [Macros](../macros/macros-and-macro-rules-syntax.md) or [attributes](../attributes/attributes.md)
* [Macro placeholders](../macros/macros-and-macro-rules-syntax.md)
* [Crates](../crates-and-source-files.md)

r[lex.keywords.strict.syntax]

```grammar,lexer
@root STRICT_KEYWORDS ->
      `_`
    | `as`
    | `async`
    | `await`
    | `break`
    | `const`
    | `continue`
    | `crate`
    | `dyn`
    | `else`
    | `enum`
    | `extern`
    | `false`
    | `fn`
    | `for`
    | `if`
    | `impl`
    | `in`
    | `let`
    | `loop`
    | `match`
    | `mod`
    | `move`
    | `mut`
    | `pub`
    | `ref`
    | `return`
    | `self`
    | `Self`
    | `static`
    | `struct`
    | `super`
    | `trait`
    | `true`
    | `type`
    | `unsafe`
    | `use`
    | `where`
    | `while`
```

r[lex.keywords.strict.edition2018]

> [!EDITION-2018]
> The following keywords were added in the 2018 edition:
>
> - `async`
> - `await`
> - `dyn`

Source: [`keywords`](https://doc.rust-lang.org/1.100.1/reference/keywords.html).
