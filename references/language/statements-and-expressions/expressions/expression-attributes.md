# Expression attributes

r[expr.attr]

r[expr.attr.restriction]
[Outer attributes](../../attributes/attributes.md) before an expression are allowed only in a few specific cases:

* Before an expression used as a [statement](../statements/statements.md).
* Elements of [array expressions](array-expressions.md), [tuple expressions](tuple-and-tuple-indexing-expressions.md), [call expressions](call-expressions.md), and tuple-style [struct](struct-expressions.md) expressions.
* The tail expression of [block expressions](block-expressions/block-evaluation-and-value.md).

r[expr.attr.never-before]
They are never allowed before:

* [Range](range-expressions.md) expressions.
* Binary operator expressions ([ArithmeticOrLogicalExpression](operator-expressions/arithmetic-and-logical-binary-operators.md), [ComparisonExpression](operator-expressions/comparison-operators.md), [LazyBooleanExpression](operator-expressions/lazy-boolean-operators.md), [TypeCastExpression](operator-expressions/casts/type-cast-expressions.md), [AssignmentExpression](operator-expressions/basic-assignments.md), [CompoundAssignmentExpression](operator-expressions/compound-assignment-and-its-operand-types.md)).

Source: [`expressions`](https://doc.rust-lang.org/1.100.1/reference/expressions.html#expression-attributes).
