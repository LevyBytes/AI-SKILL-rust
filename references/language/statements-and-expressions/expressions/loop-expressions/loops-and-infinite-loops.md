# Loops and other breakable expressions, and infinite loops with `loop`

## Loops and other breakable expressions

r[expr.loop]

r[expr.loop.syntax]

```grammar,expressions
LoopExpression ->
    LoopLabel? (
        InfiniteLoopExpression
      | PredicateLoopExpression
      | IteratorLoopExpression
      | LabelBlockExpression
    )
```

r[expr.loop.intro]
Rust supports four loop expressions:

*   A [`loop` expression](#infinite-loops) denotes an infinite loop.
*   A [`while` expression](predicate-loops-and-condition-chains.md#predicate-loops) loops until a predicate is false.
*   A [`for` expression](iterator-loops.md) extracts values from an iterator, looping until the iterator is empty.
*   A [labeled block expression](labeled-block-expressions.md) runs a loop exactly once, but allows exiting the loop early with `break`.

r[expr.loop.break-label]
All four types of loop support [`break` expressions](break-expressions.md#break-expressions), and [labels](loop-labels.md#loop-labels).

r[expr.loop.continue-label]
All except labeled block expressions support [`continue` expressions](continue-expressions.md#continue-expressions).

r[expr.loop.explicit-result]
Only `loop` and labeled block expressions support [evaluation to non-trivial values](break-and-loop-values.md#break-and-loop-values).

## Infinite loops

r[expr.loop.infinite]

r[expr.loop.infinite.syntax]

```grammar,expressions
InfiniteLoopExpression -> `loop` BlockExpression
```

r[expr.loop.infinite.intro]
A `loop` expression repeats execution of its body continuously: `loop { println!("I live."); }`.

r[expr.loop.infinite.diverging]
A `loop` expression without an associated `break` expression is [diverging](../../../type-system/divergence.md) and has type [`!`](../../../type-system/types/never-type.md).

r[expr.loop.infinite.break]
A `loop` expression containing associated [`break` expression(s)](break-expressions.md#break-expressions) may terminate, and must have type compatible with the value of the `break` expression(s).

Source: [`loop-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/loop-expr.html).
