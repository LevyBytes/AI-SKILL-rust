# `async` blocks

r[expr.block.async]

r[expr.block.async.syntax]

```grammar,expressions
AsyncBlockExpression -> `async` `move`? BlockExpression
```

r[expr.block.async.intro]
An *async block* is a variant of a block expression which evaluates to a future.

r[expr.block.async.future-result]
The final expression of the block, if present, determines the result value of the future.

r[expr.block.async.anonymous-type]
Executing an async block is similar to executing a closure expression: its immediate effect is to produce and return an anonymous type.

r[expr.block.async.future]
Whereas closures return a type that implements one or more of the [`std::ops::Fn`](../../../../core/ops/closure-traits/fn-trait.md) traits, however, the type returned for an async block implements the [`std::future::Future`](../../../../core/future/future-trait.md) trait.

r[expr.block.async.layout-unspecified]
The actual data format for this type is unspecified.

> [!NOTE]
> The future type that rustc generates is roughly equivalent to an enum with one variant per `await` point, where each variant stores the data needed to resume from its corresponding point.

r[expr.block.async.edition2018]

> [!EDITION-2018]
> Async blocks are only available beginning with Rust 2018.

## Capture modes

r[expr.block.async.capture]

Async blocks capture variables from their environment using the same [capture modes](../../../type-system/types/closure-types/capture-modes-and-unique-borrows.md#capture-modes) as closures. Like closures, when written `async { .. }` the capture mode for each variable will be inferred from the content of the block. `async move { .. }` blocks however will move all referenced variables into the resulting future.

## Async context

r[expr.block.async.context]

Because async blocks construct a future, they define an **async context** which can in turn contain [`await` expressions](../await-expressions.md). Async contexts are established by async blocks as well as the bodies of async functions, whose semantics are defined in terms of async blocks.

## Control-flow operators

r[expr.block.async.function]

r[expr.block.async.function.intro]
Async blocks act like a function boundary, much like closures.

r[expr.block.async.function.return-try]
Therefore, the `?` operator and `return` expressions both affect the output of the future, not the enclosing function or other context. That is, `return <expr>` from within an async block will return the result of `<expr>` as the output of the future. Similarly, if `<expr>?` propagates an error, that error is propagated as the result of the future.

r[expr.block.async.function.control-flow]
Finally, the `break` and `continue` keywords cannot be used to branch out from an async block. Therefore the following is illegal:

```rust,compile_fail
loop {
    async move {
        break; // error[E0267]: `break` inside of an `async` block
    }
}
```

Source: [`block-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/block-expr.html#async-blocks).
