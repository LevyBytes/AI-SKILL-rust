# Statements: the kinds of statements and their attributes

r[statement]

r[statement.syntax]

```grammar,statements
Statement ->
      `;`
    | Item
    | LetStatement
    | ExpressionStatement
    | OuterAttribute* MacroInvocationSemi
```

r[statement.intro]
A *statement* is a component of a [block](../expressions/block-expressions/block-evaluation-and-value.md), which is in turn a component of an outer [expression](../expressions/expressions.md) or [function](../../items/functions/functions.md).

r[statement.kind]
Rust has two kinds of statement: [declaration statements](item-and-let-declaration-statements.md) and [expression statements](expression-statements.md#expression-statements).

## Attributes on statements

r[statement.attribute]

Statements accept [outer attributes](../../attributes/attributes.md). The attributes that have meaning on a statement are [`cfg`](../../conditional-compilation/configuration-predicates.md), and [the lint check attributes](../../attributes/diagnostics/lint-levels-allow-expect-warn-deny-forbid.md#lint-check-attributes).

Source: [`statements`](https://doc.rust-lang.org/1.100.1/reference/statements.html).
