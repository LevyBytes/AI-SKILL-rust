# Place expressions and value expressions, mutability and temporaries

## Place expressions and value expressions

r[expr.place-value]

r[expr.place-value.intro]
Expressions are divided into two main categories: place expressions and value expressions; there is also a third, minor category of expressions called assignee expressions. Within each expression, operands may likewise occur in either place context or value context. The evaluation of an expression depends both on its own category and the context it occurs within.

r[expr.place-value.place-memory-location]
A *place expression* is an expression that represents a memory location.

r[expr.place-value.place-expr-kinds]
These expressions are [paths](path-expressions.md) which refer to local variables, [static variables](../../items/static-items/static-items.md), [dereferences](operator-expressions/the-dereference-operator.md) (`*expr`), [array indexing](array-and-slice-indexing-expressions.md#array-and-slice-indexing-expressions) expressions (`expr[expr]`), [field](field-access-expressions.md) references (`expr.f`) and parenthesized place expressions.

r[expr.place-value.value-expr-kinds]
All other expressions are value expressions.

r[expr.place-value.value-result]
A *value expression* is an expression that represents an actual value.

r[expr.place-value.place-context]
The following contexts are *place expression* contexts:

* The left operand of a [compound assignment](operator-expressions/compound-assignment-and-its-operand-types.md) expression.
* The operand of a unary [borrow](operator-expressions/borrow-operators.md), [raw borrow](operator-expressions/raw-borrow-operators.md) or [dereference](operator-expressions/the-dereference-operator.md) operator.
* The operand of a [field expression](field-access-expressions.md).
* The indexed operand of an [array indexing expression](array-and-slice-indexing-expressions.md).
* The tuple operand of a [tuple indexing expression](tuple-and-tuple-indexing-expressions.md).
* The operand of any [implicit borrow](implicit-borrows-and-overloading-traits.md#implicit-borrows).
* The initializer of a [let statement](../statements/item-and-let-declaration-statements.md#let-statements).
* The [scrutinee](../../appendices/glossary/expression-statement-scrutinee-and-turbofish.md#scrutinee) of an [`if let`](if-expressions/if-let-patterns.md#if-let-patterns), [`match`](match-expressions/scrutinee-and-arms.md), or [`while let`](loop-expressions/while-let-patterns.md#while-let-patterns) expression.
* The base of a [functional update](field-values-and-functional-update-syntax.md#functional-update-syntax) struct expression.

> [!NOTE]
> Historically, place expressions were called *lvalues* and value expressions were called *rvalues*.

r[expr.place-value.assignee]
An *assignee expression* is an expression that appears in the left operand of an [assignment](operator-expressions/basic-assignments.md#assignment-expressions) expression. Explicitly, the assignee expressions are:

- Place expressions.
- [Underscores](underscore-expressions.md).
- [Tuples](tuple-and-tuple-indexing-expressions.md) of assignee expressions.
- [Slices](array-and-slice-indexing-expressions.md) of assignee expressions.
- [Tuple structs](../../items/structs.md) of assignee expressions.
- [Structs](struct-expressions.md) of assignee expressions (with optionally named fields).
- [Unit structs](../../items/structs.md)

r[expr.place-value.parenthesis]
Arbitrary parenthesisation is permitted inside assignee expressions.

## Mutability

r[expr.mut]

r[expr.mut.intro]
For a place expression to be [assigned](operator-expressions/basic-assignments.md#assignment-expressions) to, mutably [borrowed](operator-expressions/borrow-operators.md), [implicitly mutably borrowed](implicit-borrows-and-overloading-traits.md#implicit-borrows), or bound to a pattern containing `ref mut`, it must be _mutable_. We call these *mutable place expressions*. In contrast, other place expressions are called *immutable place expressions*.

r[expr.mut.valid-places]
The following expressions can be mutable place expression contexts:

* Mutable [variables](../../memory-allocation-and-variables.md) which are not currently borrowed.
* [Mutable `static` items](../../items/static-items/mutable-statics.md).
* [Temporary values](#temporaries).
* [Fields](field-access-expressions.md): this evaluates the subexpression in a mutable place expression context.
* [Dereferences](operator-expressions/the-dereference-operator.md) of a `*mut T` pointer.
* Dereference of a variable, or field of a variable, with type `&mut T`. Note: This is an exception to the requirement of the next rule.
* Dereferences of a type that implements `DerefMut`: this then requires that the value being dereferenced is evaluated in a mutable place expression context.
* [Array indexing](array-and-slice-indexing-expressions.md#array-and-slice-indexing-expressions) of a type that implements `IndexMut`: this then evaluates the value being indexed, but not the index, in mutable place expression context.

## Temporaries

r[expr.temporary]

When using a value expression in most place expression contexts, a temporary unnamed memory location is created and initialized to that value. The expression evaluates to that location instead, except if [promoted](../../type-system/destructors/temporary-lifetime-extension-and-promotion.md#constant-promotion) to a `static`. The [drop scope](../../type-system/destructors/drop-scopes.md) of the temporary is usually the end of the enclosing statement.

Source: [`expressions`](https://doc.rust-lang.org/1.100.1/reference/expressions.html#place-expressions-and-value-expressions).
