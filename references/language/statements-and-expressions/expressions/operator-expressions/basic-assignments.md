# Assignment expressions: basic assignments

## Assignment expressions

r[expr.assign]

r[expr.assign.syntax]

```grammar,expressions
AssignmentExpression -> Expression `=` Expression
```

r[expr.assign.intro]
An *assignment expression* moves a value into a specified place.

r[expr.assign.assignee]
An assignment expression consists of a [mutable](../place-and-value-expressions.md#mutability) [assignee expression](../place-and-value-expressions.md#place-expressions-and-value-expressions), the *assignee operand*, followed by an equals sign (`=`) and a [value expression](../place-and-value-expressions.md#place-expressions-and-value-expressions), the *assigned value operand*.

r[expr.assign.behavior-basic]
In its most basic form, an assignee expression is a [place expression](../place-and-value-expressions.md#place-expressions-and-value-expressions), and we discuss this case first.

r[expr.assign.behavior-destructuring]
The more general case of destructuring assignment is discussed below, but this case always decomposes into sequential assignments to place expressions, which may be considered the more fundamental case.

## Basic assignments

r[expr.assign.basic]

r[expr.assign.evaluation-order]
Evaluating assignment expressions begins by evaluating its operands. The assigned value operand is evaluated first, followed by the assignee expression.

r[expr.assign.destructuring-order]
For destructuring assignment, subexpressions of the assignee expression are evaluated left-to-right.

> [!NOTE]
> This is different than other expressions in that the right operand is evaluated before the left one.

r[expr.assign.drop-target]
It then has the effect of first [dropping](../../../type-system/destructors/destructors.md) the value at the assigned place, unless the place is an uninitialized local variable or an uninitialized field of a local variable.

r[expr.assign.behavior]
Next it either [copies or moves](../moved-and-copied-types.md#moved-and-copied-types) the assigned value to the assigned place.

r[expr.assign.result]
An assignment expression always produces [the unit value](../../../type-system/types/tuple-types.md).

Example:

```rust
let mut x = 0;
let y = 0;
x = y;
```

Source: [`operator-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/operator-expr.html#assignment-expressions).
