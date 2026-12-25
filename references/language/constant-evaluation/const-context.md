# Const context: where evaluation at compile time is required

r[const-eval.const-context]

r[const-eval.const-context.def]
A _const context_ is one of the following:

r[const-eval.const-context.array-length]

* [Array type length expressions](../type-system/types/array-types.md)

r[const-eval.const-context.repeat-length]

* [Array repeat length expressions](../statements-and-expressions/expressions/array-expressions.md)

r[const-eval.const-context.init]

* The initializer of
  * [constants](../items/constant-items/constant-items.md)
  * [statics](../items/static-items/static-items.md)
  * [enum discriminants](../items/enumerations/explicit-and-implicit-discriminants.md)

r[const-eval.const-context.generic]

* A [const generic argument](../items/generic-parameters/const-generic-parameters-and-allowed-types.md)

r[const-eval.const-context.block]

* A [const block](../statements-and-expressions/expressions/block-expressions/const-blocks.md#const-blocks)

r[const-eval.const-context.outer-generics]
Array type length expressions, array repeat length expressions, and const generic arguments are restricted in their use of outer generic parameters: such an expression must either be a single const generic parameter, or an expression that does not reference any generic parameters.

Source: [`const_eval`](https://doc.rust-lang.org/1.100.1/reference/const_eval.html#const-context).
