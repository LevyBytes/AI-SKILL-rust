# Const functions

r[const-eval.const-fn]

r[const-eval.const-fn.intro]
A _const function_ is a function that can be called from a const context. It is defined with the `const` qualifier, and also includes [tuple struct](../items/structs.md) and [tuple enum variant](../items/enumerations/enum-syntax-and-constructors.md) constructors.

> [!EXAMPLE]
> ```rust
> const fn square(x: i32) -> i32 { x * x }
>
> const VALUE: i32 = square(12);
> ```

r[const-eval.const-fn.const-context]
When called from a const context, a const function is interpreted by the compiler at compile time. The interpretation happens in the environment of the compilation target and not the host. So `usize` is `32` bits if you are compiling against a `32` bit system, irrelevant of whether you are building on a `64` bit or a `32` bit system.

r[const-eval.const-fn.outside-context]
When a const function is called from outside a const context, it behaves the same as if it did not have the `const` qualifier.

r[const-eval.const-fn.body-restriction]
The body of a const function may only use [constant expressions](constant-expressions.md#constant-expressions).

r[const-eval.const-fn.async]
Const functions are not allowed to be [async](../items/functions/async-functions.md).

r[const-eval.const-fn.type-restrictions]
The types of a const function's parameters and return type are restricted to those that are compatible with a const context.

Source: [`const_eval`](https://doc.rust-lang.org/1.100.1/reference/const_eval.html#const-functions).
