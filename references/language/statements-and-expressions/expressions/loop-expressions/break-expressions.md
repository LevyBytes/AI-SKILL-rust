# `break` expressions

r[expr.loop.break]

r[expr.loop.break.syntax]

```grammar,expressions
BreakExpression -> `break` LIFETIME_OR_LABEL? Expression?
```

r[expr.loop.break.intro]
When `break` is encountered, execution of the associated loop body is immediately terminated, for example:

```rust
let mut last = 0;
for x in 1..100 {
    if x > 12 {
        break;
    }
    last = x;
}
assert_eq!(last, 12);
```

r[expr.loop.break.diverging]
A `break` expression is [diverging](../../../type-system/divergence.md) and has a type of [`!`](../../../type-system/types/never-type.md).

r[expr.loop.break.label]
A `break` expression is normally associated with the innermost `loop`, `for` or `while` loop enclosing the `break` expression, but a [label](loop-labels.md#loop-labels) can be used to specify which enclosing loop is affected. Example:

```rust
'outer: loop {
    while true {
        break 'outer;
    }
}
```

r[expr.loop.break.value]
A `break` expression is only permitted in the body of a loop, and has one of the forms `break`, `break 'label` or ([see below](break-and-loop-values.md#break-and-loop-values)) `break EXPR` or `break 'label EXPR`.

r[expr.loop.break-value.implicit-value]
In a [`loop` with break expressions](break-and-loop-values.md) or a [labeled block expression](labeled-block-expressions.md), a `break` without an expression is equivalent to `break ()`.

Source: [`loop-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/loop-expr.html#break-expressions).
