# Expressions summary: grammar of array, tuple and struct expressions, calls, closures and loops

```grammar,expressions
ArrayExpression -> `[` ArrayElements? `]`

ArrayElements ->
      Expression ( `,` Expression )* `,`?
    | Expression `;` Expression
```

```grammar,expressions
IndexExpression -> Expression `[` Expression `]`
```

```grammar,expressions
TupleExpression -> `(` TupleElements? `)`

TupleElements -> ( Expression `,` )+ Expression?
```

```grammar,expressions
TupleIndexingExpression -> Expression `.` TUPLE_INDEX
```

```grammar,expressions
StructExpression ->
    PathInExpression `{` (StructExprFields | StructBase)? `}`

StructExprFields ->
    StructExprField (`,` StructExprField)* (`,` StructBase | `,`?)

StructExprField ->
    OuterAttribute*
    (
        IDENTIFIER
      | (IDENTIFIER | TUPLE_INDEX) `:` Expression
    )

StructBase -> `..` Expression
```

```grammar,expressions
CallExpression -> Expression `(` CallParams? `)`

CallParams -> Expression ( `,` Expression )* `,`?
```

```grammar,expressions
MethodCallExpression -> Expression `.` PathExprSegment `(`CallParams? `)`
```

```grammar,expressions
FieldExpression -> Expression `.` IDENTIFIER
```

```grammar,expressions
ClosureExpression ->
    `async`?[^cl-async-edition]
    `move`?
    ( `||` | `|` ClosureParameters? `|` )
    (Expression | `->` TypeNoBounds BlockExpression)

ClosureParameters -> ClosureParam (`,` ClosureParam)* `,`?

ClosureParam -> OuterAttribute* PatternNoTopAlt ( `:` Type )?
```

```grammar,expressions
LoopExpression ->
    LoopLabel? (
        InfiniteLoopExpression
      | PredicateLoopExpression
      | IteratorLoopExpression
      | LabelBlockExpression
    )
```

```grammar,expressions
InfiniteLoopExpression -> `loop` BlockExpression
```

```grammar,expressions
PredicateLoopExpression -> `while` Conditions BlockExpression
```

```grammar,expressions
IteratorLoopExpression ->
    `for` Pattern `in` Expression _except [StructExpression]_ BlockExpression
```

```grammar,expressions
LoopLabel -> LIFETIME_OR_LABEL `:`
```

```grammar,expressions
BreakExpression -> `break` LIFETIME_OR_LABEL? Expression?
```

Source: [`grammar`](https://doc.rust-lang.org/1.100.1/reference/grammar.html#expressions-summary).
