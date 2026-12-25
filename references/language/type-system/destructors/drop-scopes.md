# Drop scopes and how they nest

r[destructors.scope]

r[destructors.scope.intro]
Each variable or temporary is associated to a *drop scope*. When control flow leaves a drop scope all variables associated to that scope are dropped in reverse order of declaration (for variables) or creation (for temporaries).

r[destructors.scope.desugaring]
Drop scopes can be determined by replacing [`for`](../../statements-and-expressions/expressions/loop-expressions/iterator-loops.md), [`if`](../../statements-and-expressions/expressions/if-expressions/if-conditions-and-branches.md), and [`while`](../../statements-and-expressions/expressions/loop-expressions/predicate-loops-and-condition-chains.md#predicate-loops) expressions with equivalent expressions using [`match`](../../statements-and-expressions/expressions/match-expressions/scrutinee-and-arms.md), [`loop`](../../statements-and-expressions/expressions/loop-expressions/loops-and-infinite-loops.md#infinite-loops) and `break`.

r[destructors.scope.operators]
Overloaded operators are not distinguished from built-in operators and [binding modes](../../patterns/binding-modes.md) are not considered.

r[destructors.scope.list]
Given a function, or closure, there are drop scopes for:

r[destructors.scope.function]

* The entire function

r[destructors.scope.statement]

* Each [statement](../../statements-and-expressions/statements/statements.md)

r[destructors.scope.expression]

* Each [expression](../../statements-and-expressions/expressions/expressions.md)

r[destructors.scope.block]

* Each block, including the function body
    * In the case of a [block expression](../../statements-and-expressions/expressions/block-expressions/block-evaluation-and-value.md), the scope for the block and the expression are the same scope.

r[destructors.scope.match-arm]

* Each arm of a `match` expression

r[destructors.scope.nesting]
Drop scopes are nested within one another as follows:

r[destructors.scope.nesting-function]

* The entire function scope is the outer most scope.

r[destructors.scope.nesting-function-body]

* The function body block is contained within the scope of the entire function.

r[destructors.scope.nesting-expr-statement]

* The parent of the expression in an expression statement is the scope of the statement.

r[destructors.scope.nesting-let-initializer]

* The parent of the initializer of a [`let` statement](../../statements-and-expressions/statements/item-and-let-declaration-statements.md#let-statements) is the `let` statement's scope.

r[destructors.scope.nesting-statement]

* The parent of a statement scope is the scope of the block that contains the statement.

r[destructors.scope.nesting-match-guard]

* The parent of the expression for a `match` guard is the scope of the arm that the guard is for.

r[destructors.scope.nesting-match-arm]

* The parent of the expression after the `=>` in a `match` expression is the scope of the arm that it's in.

r[destructors.scope.nesting-match]

* The parent of the arm scope is the scope of the `match` expression that it belongs to.

r[destructors.scope.nesting-other]

* The parent of all other scopes is the scope of the immediately enclosing expression.

r[destructors.scope.nesting-drop-order]
When multiple scopes are left at once, such as when returning from a function, variables are dropped from the inside outwards.

Source: [`destructors`](https://doc.rust-lang.org/1.100.1/reference/destructors.html#drop-scopes).
