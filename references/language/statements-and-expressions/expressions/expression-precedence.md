# Expression precedence

r[expr.precedence]

The precedence of Rust operators and expressions is ordered as follows, going from strong to weak. Binary Operators at the same precedence level are grouped in the order given by their associativity.

| Operator/Expression         | Associativity       |
|-----------------------------|---------------------|
| [Paths](path-expressions.md)          |                     |
| [Method calls](method-call-expressions.md) |                     |
| [Field expressions](field-access-expressions.md) | left to right   |
| [Function calls](call-expressions.md), [array indexing](array-and-slice-indexing-expressions.md) | |
| [`?`](operator-expressions/try-operator-on-option-result-and-control-flow.md)             |                     |
| Unary [`-`](operator-expressions/negation-operators.md) [`!`](operator-expressions/negation-operators.md) [`*`](operator-expressions/the-dereference-operator.md) [borrow](operator-expressions/borrow-operators.md) | |
| [`as`](operator-expressions/casts/type-cast-expressions.md)             | left to right       |
| [`*`](operator-expressions/arithmetic-and-logical-binary-operators.md) [`/`](operator-expressions/arithmetic-and-logical-binary-operators.md) [`%`](operator-expressions/arithmetic-and-logical-binary-operators.md) | left to right       |
| [`+`](operator-expressions/arithmetic-and-logical-binary-operators.md) [`-`](operator-expressions/arithmetic-and-logical-binary-operators.md) | left to right       |
| [`<<`](operator-expressions/arithmetic-and-logical-binary-operators.md) [`>>`](operator-expressions/arithmetic-and-logical-binary-operators.md) | left to right     |
| [`&`](operator-expressions/arithmetic-and-logical-binary-operators.md)     | left to right       |
| [`^`](operator-expressions/arithmetic-and-logical-binary-operators.md)     | left to right       |
| [`\|`](operator-expressions/arithmetic-and-logical-binary-operators.md) | left to right       |
| [`==`](operator-expressions/comparison-operators.md) [`!=`](operator-expressions/comparison-operators.md) [`<`](operator-expressions/comparison-operators.md) [`>`](operator-expressions/comparison-operators.md) [`<=`](operator-expressions/comparison-operators.md) [`>=`](operator-expressions/comparison-operators.md) | Require parentheses |
| [`&&`](operator-expressions/lazy-boolean-operators.md)     | left to right       |
| [`\|\|`](operator-expressions/lazy-boolean-operators.md) | left to right       |
| [`..`](range-expressions.md) [`..=`](range-expressions.md) | Require parentheses |
| [`=`](operator-expressions/basic-assignments.md) [`+=`](operator-expressions/compound-assignment-and-its-operand-types.md) [`-=`](operator-expressions/compound-assignment-and-its-operand-types.md) [`*=`](operator-expressions/compound-assignment-and-its-operand-types.md) [`/=`](operator-expressions/compound-assignment-and-its-operand-types.md) [`%=`](operator-expressions/compound-assignment-and-its-operand-types.md)   [`&=`](operator-expressions/compound-assignment-and-its-operand-types.md) [`\|=`](operator-expressions/compound-assignment-and-its-operand-types.md) [`^=`](operator-expressions/compound-assignment-and-its-operand-types.md) [`<<=`](operator-expressions/compound-assignment-and-its-operand-types.md) [`>>=`](operator-expressions/compound-assignment-and-its-operand-types.md) | right to left |
| [`return`](return-expressions.md) [`break`](loop-expressions/break-expressions.md) [closures](closure-expressions.md)  | |

Source: [`expressions`](https://doc.rust-lang.org/1.100.1/reference/expressions.html#expression-precedence).
