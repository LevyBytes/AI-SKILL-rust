# Constant evaluation: which expressions are constant expressions

## Constant evaluation

r[const-eval]

r[const-eval.intro]
Constant evaluation is the process of computing the result of [expressions](../statements-and-expressions/expressions/expressions.md) during compilation. Only a subset of all expressions can be evaluated at compile-time.

## Constant expressions

r[const-eval.const-expr]

r[const-eval.const-expr.intro]
Certain forms of expressions, called constant expressions, can be evaluated at compile time.

r[const-eval.const-expr.const-context]
Expressions in a [const context](const-context.md) must be constant expressions.

r[const-eval.const-expr.evaluation]
Expressions in const contexts are always evaluated at compile time.

r[const-eval.const-expr.runtime-context]
Outside of const contexts, constant expressions *may* be, but are not guaranteed to be, evaluated at compile time.

r[const-eval.const-expr.error]
Behaviors such as out of bounds [array indexing](../statements-and-expressions/expressions/array-and-slice-indexing-expressions.md#array-and-slice-indexing-expressions) or [overflow](../statements-and-expressions/expressions/operator-expressions/overflow.md#overflow) are compiler errors if the value must be evaluated at compile time (i.e. in const contexts). Otherwise, these behaviors are warnings, but will likely panic at run-time.

r[const-eval.const-expr.list]
The following expressions are constant expressions, so long as any operands are also constant expressions and do not cause any [`Drop::drop`](../type-system/destructors/destructors.md) calls to be run.

r[const-eval.const-expr.literal]

* [Literals](../statements-and-expressions/expressions/literal-expressions/literal-and-boolean-literal-expressions.md).

r[const-eval.const-expr.parameter]

* [Const parameters](../items/generic-parameters/generic-parameters.md).

r[const-eval.const-expr.path-item]

* [Paths](../statements-and-expressions/expressions/path-expressions.md) to [functions](../items/functions/functions.md) and [constants](../items/constant-items/constant-items.md). Recursively defining constants is not allowed.

r[const-eval.const-expr.path-static]

* Paths to [statics](../items/static-items/static-items.md) with these restrictions:
  * Writes to `static` items are not allowed in any constant evaluation context.
  * Reads from `extern` statics are not allowed in any constant evaluation context.
  * If the evaluation is *not* carried out in an initializer of a `static` item, then reads from any mutable `static` are not allowed. A mutable `static` is a `static mut` item, or a `static` item with an interior-mutable type.

  These requirements are checked only when the constant is evaluated. In other words, having such accesses syntactically occur in const contexts is allowed as long as they never get executed.

r[const-eval.const-expr.tuple]

* [Tuple expressions](../statements-and-expressions/expressions/tuple-and-tuple-indexing-expressions.md).

r[const-eval.const-expr.array]

* [Array expressions](../statements-and-expressions/expressions/array-expressions.md).

r[const-eval.const-expr.constructor]

* [Struct expressions](../statements-and-expressions/expressions/struct-expressions.md).

r[const-eval.const-expr.block]

* [Block expressions](../statements-and-expressions/expressions/block-expressions/block-evaluation-and-value.md), including `unsafe` and `const` blocks.
    * [let statements](../statements-and-expressions/statements/item-and-let-declaration-statements.md#let-statements) and thus irrefutable [patterns](../patterns/patterns.md), including mutable bindings
    * [assignment expressions](../statements-and-expressions/expressions/operator-expressions/basic-assignments.md#assignment-expressions)
    * [compound assignment expressions](../statements-and-expressions/expressions/operator-expressions/compound-assignment-and-its-operand-types.md)
    * [expression statements](../statements-and-expressions/statements/expression-statements.md#expression-statements)

r[const-eval.const-expr.field]

* [Field expressions](../statements-and-expressions/expressions/field-access-expressions.md).

r[const-eval.const-expr.index]

* [Array and slice indexing expressions](../statements-and-expressions/expressions/array-and-slice-indexing-expressions.md#array-and-slice-indexing-expressions), where the index is a `usize`.

r[const-eval.const-expr.range]

* [Range expressions](../statements-and-expressions/expressions/range-expressions.md).

r[const-eval.const-expr.closure]

* [Closure expressions](../statements-and-expressions/expressions/closure-expressions.md) which don't capture variables from the environment.

Source: [`const_eval`](https://doc.rust-lang.org/1.100.1/reference/const_eval.html).
