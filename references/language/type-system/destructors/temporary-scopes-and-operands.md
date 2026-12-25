# Temporary scopes and operands

## Temporary scopes

r[destructors.scope.temporary]

r[destructors.scope.temporary.intro]
The *temporary scope* of an expression is the scope that is used for the temporary variable that holds the result of that expression when used in a [place context](../../statements-and-expressions/expressions/place-and-value-expressions.md#place-expressions-and-value-expressions), unless it is [promoted](temporary-lifetime-extension-and-promotion.md#constant-promotion).

r[destructors.scope.temporary.enclosing]
Apart from lifetime extension, the temporary scope of an expression is the smallest scope that contains the expression and is one of the following:

* The entire function.
* A statement.
* The body of an [`if`](../../statements-and-expressions/expressions/if-expressions/if-conditions-and-branches.md), [`while`](../../statements-and-expressions/expressions/loop-expressions/predicate-loops-and-condition-chains.md#predicate-loops) or [`loop`](../../statements-and-expressions/expressions/loop-expressions/loops-and-infinite-loops.md#infinite-loops) expression.
* The `else` block of an `if` expression.
* The non-pattern matching condition expression of an `if` or `while` expression or a non-pattern-matching `match` [guard condition operand](../../statements-and-expressions/expressions/match-expressions/match-guard-chains.md#match-guard-chains).
* The pattern-matching guard, if present, and body expression for a `match` arm.
* Each operand of a [lazy boolean expression](../../statements-and-expressions/expressions/operator-expressions/lazy-boolean-operators.md#lazy-boolean-operators).
* The pattern-matching condition(s) and consequent body of [`if`](../../statements-and-expressions/expressions/if-expressions/if-conditions-and-branches.md) (destructors.scope.temporary.edition2024).
* The pattern-matching condition and loop body of [`while`](../../statements-and-expressions/expressions/loop-expressions/predicate-loops-and-condition-chains.md#predicate-loops).
* The entirety of the tail expression of a block (destructors.scope.temporary.edition2024).

> [!NOTE]
> The [scrutinee](../../appendices/glossary/expression-statement-scrutinee-and-turbofish.md#scrutinee) of a `match` expression is not a temporary scope, so temporaries in the scrutinee can be dropped after the `match` expression. For example, the temporary for `1` in `match 1 { ref mut z => z };` lives until the end of the statement.

> [!NOTE]
> The desugaring of a [destructuring assignment](../../statements-and-expressions/expressions/operator-expressions/destructuring-assignment-syntax-and-desugaring.md) restricts the temporary scope of its assigned value operand (the RHS). For details, see [expr.assign.destructure.tmp-scopes](../../statements-and-expressions/expressions/operator-expressions/destructuring-assignment-syntax-and-desugaring.md).

r[destructors.scope.temporary.edition2024]

> [!EDITION-2024]
> The 2024 edition added two new temporary scope narrowing rules: `if let` temporaries are dropped before the `else` block, and temporaries of tail expressions of blocks are dropped immediately after the tail expression is evaluated.

Some examples:

The full example is in [temporary-scopes-and-operands-example.rs](../../../../assets/language/temporary-scopes-and-operands-example.rs), 49 lines.

## Operands

r[destructors.scope.operands]

Temporaries are also created to hold the result of operands to an expression while the other operands are evaluated. The temporaries are associated to the scope of the expression with that operand. Since the temporaries are moved from once the expression is evaluated, dropping them has no effect unless one of the operands to an expression breaks out of the expression, returns, or [panics](../../panic/panic-and-panic-strategy.md).

```rust
# struct PrintOnDrop(&'static str);
# impl Drop for PrintOnDrop {
#     fn drop(&mut self) {
#         println!("drop({})", self.0);
#     }
# }
loop {
    // Tuple expression doesn't finish evaluating so operands drop in reverse order
    (
        PrintOnDrop("Outer tuple first"),
        PrintOnDrop("Outer tuple second"),
        (
            PrintOnDrop("Inner tuple first"),
            PrintOnDrop("Inner tuple second"),
            break,
        ),
        PrintOnDrop("Never created"),
    );
}
```

Source: [`destructors`](https://doc.rust-lang.org/1.100.1/reference/destructors.html#temporary-scopes).
