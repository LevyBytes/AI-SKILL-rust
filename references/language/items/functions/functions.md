# Functions: declaration syntax, return type and the `const` qualifier

r[items.fn]

r[items.fn.syntax]

```grammar,items
Function ->
    FunctionQualifiers `fn` IDENTIFIER GenericParams?
        `(` FunctionParameters? `)`
        FunctionReturnType? WhereClause?
        ( BlockExpression | `;` )

FunctionQualifiers -> `const`? `async`?[^async-edition] ItemSafety?[^extern-qualifiers] (`extern` Abi?)?

ItemSafety -> `safe`[^extern-safe] | `unsafe`

Abi -> STRING_LITERAL | RAW_STRING_LITERAL

FunctionParameters ->
      SelfParam `,`?
    | (SelfParam `,`)? FunctionParam (`,` FunctionParam)* `,`?

SelfParam -> OuterAttribute* ( ShorthandSelf | TypedSelf )

ShorthandSelf -> (`&` | `&` Lifetime)? `mut`? `self`

TypedSelf -> `mut`? `self` `:` Type

FunctionParam -> OuterAttribute* ( FunctionParamPattern | `...` | Type[^fn-param-2015] )

FunctionParamPattern -> PatternNoTopAlt `:` ( Type | `...` )

FunctionReturnType -> `->` Type
```

r[items.fn.intro]
A _function_ consists of a [block](../../statements-and-expressions/expressions/block-expressions/block-evaluation-and-value.md) (that's the _body_ of the function), along with a name, a set of parameters, and an output type. Other than a name, all these are optional.

r[items.fn.namespace]
Functions are declared with the keyword `fn` which defines the given name in the [value namespace](../../names/namespaces.md) of the module or block where it is located.

r[items.fn.signature]
Functions may declare a set of *input* [*variables*](../../memory-allocation-and-variables.md) as parameters, through which the caller passes arguments into the function, and the *output* [*type*](../../type-system/types/type-expressions.md) of the value the function will return to its caller on completion.

r[items.fn.implicit-return]
If the output type is not explicitly stated, it is the [unit type](../../type-system/types/tuple-types.md).

r[items.fn.fn-item-type]
When referred to, a _function_ yields a first-class *value* of the corresponding [zero-sized](../../appendices/glossary/values-size-alignment-arrays-and-initialization.md) [*function item type*](../../type-system/types/function-item-types.md), which when called evaluates to a direct call to the function.

For example, this is a simple function:

```rust
fn answer_to_life_the_universe_and_everything() -> i32 {
    return 42;
}
```

r[items.fn.safety-qualifiers]
The `safe` function is semantically only allowed when used in an [`extern` block](../external-blocks/external-blocks.md).

## Const functions

r[items.fn.const]

See [const functions](../../constant-evaluation/const-functions.md#const-functions) for the definition of const functions.

[^async-edition]: The `async` qualifier is not allowed in the 2015 edition.
[^extern-qualifiers]: *Relevant to editions earlier than Rust 2024*: Within `extern` blocks, the `safe` or `unsafe` function qualifier is only allowed when the `extern` is qualified as `unsafe`.
[^extern-safe]: The `safe` function qualifier is only allowed semantically within `extern` blocks.
[^fn-param-2015]: Function parameters with only a type are only allowed in an associated function of a [trait item](../traits/traits.md) in the 2015 edition.

Source: [`functions`](https://doc.rust-lang.org/1.100.1/reference/items/functions.html).
