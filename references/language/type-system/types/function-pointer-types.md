# Function pointer types

r[type.fn-pointer]

r[type.fn-pointer.syntax]

```grammar,types
BareFunctionType ->
    ForLifetimes? FunctionTypeQualifiers `fn`
       `(` FunctionParametersMaybeNamedVariadic? `)` BareFunctionReturnType?

FunctionTypeQualifiers -> `unsafe`? (`extern` Abi?)?

BareFunctionReturnType -> `->` TypeNoBounds

FunctionParametersMaybeNamedVariadic ->
    MaybeNamedFunctionParameters | MaybeNamedFunctionParametersVariadic

MaybeNamedFunctionParameters ->
    MaybeNamedParam ( `,` MaybeNamedParam )* `,`?

MaybeNamedParam ->
    OuterAttribute* ( ( IDENTIFIER | `_` ) `:` )? Type

MaybeNamedFunctionParametersVariadic ->
    ( MaybeNamedParam `,` )* MaybeNamedParam `,` OuterAttribute* `...`
```

r[type.fn-pointer.intro]
A function pointer type, written using the `fn` keyword, refers to a function whose identity is not necessarily known at compile-time.

An example where `Binop` is defined as a function pointer type:

```rust
fn add(x: i32, y: i32) -> i32 {
    x + y
}

let mut x = add(5,7);

type Binop = fn(i32, i32) -> i32;
let bo: Binop = add;
x = bo(5,7);
```

r[type.fn-pointer.coercion]
Function pointers can be created via a coercion from both [function items](function-item-types.md) and non-capturing, non-async [closures](closure-types/closure-types.md).

r[type.fn-pointer.qualifiers]
The `unsafe` qualifier indicates that the type's value is an [unsafe function](../../unsafety/the-unsafe-keyword.md), and the `extern` qualifier indicates it is an [extern function](../../items/functions/extern-function-qualifier.md).

r[type.fn-pointer.constraint-variadic]
For the function to be variadic, its `extern` ABI must be one of those listed in [items.extern.variadic.conventions](../../items/external-blocks/variadic-functions.md).

r[type.fn-pointer.extern-custom]
An `extern "custom"` function pointer must follow the rules in [items.fn.extern.custom.signature](../../items/functions/extern-custom-functions.md).

## Attributes on function pointer parameters

r[type.fn-pointer.attributes]

Attributes on function pointer parameters follow the same rules and restrictions as [regular function parameters](../../items/functions/attributes-on-functions-and-parameters.md#attributes-on-function-parameters).

Source: [`function-pointer`](https://doc.rust-lang.org/1.100.1/reference/types/function-pointer.html).
