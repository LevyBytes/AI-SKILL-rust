# `match` expressions: how patterns are compared, and attributes on match arms

## `match` expressions

r[expr.match]

r[expr.match.syntax]

```grammar,expressions
MatchExpression ->
    `match` Scrutinee `{`
        InnerAttribute*
        MatchArms?
    `}`

Scrutinee -> Expression _except [StructExpression]_

MatchArms ->
    ( MatchArm `=>` ( ExpressionWithoutBlock `,` | ExpressionWithBlock `,`? ) )*
    MatchArm `=>` Expression `,`?

MatchArm -> OuterAttribute* Pattern MatchArmGuard?

MatchArmGuard -> `if` MatchConditions

MatchConditions ->
     MatchGuardChain
   | Expression

MatchGuardChain -> MatchGuardCondition ( `&&` MatchGuardCondition )*

MatchGuardCondition ->
     Expression _except [ExcludedMatchConditions]_
   | OuterAttribute* `let` Pattern `=` MatchGuardScrutinee

MatchGuardScrutinee -> Expression _except [ExcludedMatchConditions]_

@root ExcludedMatchConditions ->
      LazyBooleanExpression
    | RangeExpr
    | RangeFromExpr
    | RangeInclusiveExpr
    | AssignmentExpression
    | CompoundAssignmentExpression
```

r[expr.match.intro]
A *`match` expression* branches on a pattern. The exact form of matching that occurs depends on the [pattern](../../../patterns/patterns.md).

r[expr.match.scrutinee]
A `match` expression has a *[scrutinee](../../../appendices/glossary/expression-statement-scrutinee-and-turbofish.md#scrutinee) expression*, which is the value to compare to the patterns.

r[expr.match.scrutinee-constraint]
The scrutinee expression and the patterns must have the same type.

r[expr.match.scrutinee-behavior]
A `match` behaves differently depending on whether or not the scrutinee expression is a [place expression or value expression](../place-and-value-expressions.md#place-expressions-and-value-expressions).

r[expr.match.scrutinee-value]
If the scrutinee expression is a [value expression](../place-and-value-expressions.md#place-expressions-and-value-expressions), it is first evaluated into a temporary location, and the resulting value is sequentially compared to the patterns in the arms until a match is found. The first arm with a matching pattern is chosen as the branch target of the `match`, any variables bound by the pattern are assigned to local variables in the arm's block, and control enters the block.

r[expr.match.scrutinee-place]
When the scrutinee expression is a [place expression](../place-and-value-expressions.md#place-expressions-and-value-expressions), the match does not allocate a temporary location; however, a by-value binding may copy or move from the memory location. When possible, it is preferable to match on place expressions, as the lifetime of these matches inherits the lifetime of the place expression rather than being restricted to the inside of the match.

An example of a `match` expression:

```rust
let x = 1;

match x {
    1 => println!("one"),
    2 => println!("two"),
    3 => println!("three"),
    4 => println!("four"),
    5 => println!("five"),
    _ => println!("something else"),
}
```

## Attributes on match arms

r[expr.match.attributes]

r[expr.match.attributes.outer]
Outer attributes are allowed on match arms. The only attributes that have meaning on match arms are [`cfg`](../../../conditional-compilation/configuration-predicates.md) and the [lint check attributes](../../../attributes/diagnostics/lint-levels-allow-expect-warn-deny-forbid.md#lint-check-attributes).

r[expr.match.attributes.inner]
[Inner attributes](../../../attributes/attributes.md) are allowed directly after the opening brace of the match expression in the same expression contexts as [attributes on block expressions](../block-expressions/attributes-on-block-expressions.md#attributes-on-block-expressions).

Source: [`match-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/match-expr.html).
