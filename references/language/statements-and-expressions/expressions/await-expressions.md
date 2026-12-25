# Await expressions: task context and desugaring

r[expr.await]

r[expr.await.syntax]

```grammar,expressions
AwaitExpression -> Expression `.` `await`
```

r[expr.await.intro]
An `await` expression is a syntactic construct for suspending a computation provided by an implementation of `std::future::IntoFuture` until the given future is ready to produce a value.

r[expr.await.construct]
The syntax for an await expression is an expression with a type that implements the [`IntoFuture`](../../../core/future/into-future-trait.md) trait, called the *future operand*, then the token `.`, and then the `await` keyword.

r[expr.await.allowed-positions]
Await expressions are legal only within an [async context](block-expressions/async-blocks.md#async-context), like an [`async fn`](../../items/functions/async-functions.md), [`async` closure](async-closures.md#async-closures), or [`async` block](block-expressions/async-blocks.md#async-blocks).

r[expr.await.effects]
More specifically, an await expression has the following effect.

1. Create a future by calling [`IntoFuture::into_future`](../../../core/future/into-future-method.md) on the future operand.
2. Evaluate the future to a [future](../../../core/future/future-trait.md) `tmp`;
3. Pin `tmp` using [`Pin::new_unchecked`](../../../core/pin/pin-struct/new-unchecked.md);
4. This pinned future is then polled by calling the [`Future::poll`](../../../core/future/future-poll.md) method and passing it the current [task context](#task-context);
5. If the call to `poll` returns [`Poll::Pending`](../../../core/task/poll-enum/poll-enum.md), then the future returns `Poll::Pending`, suspending its state so that, when the surrounding async context is re-polled, execution returns to step 3;
6. Otherwise the call to `poll` must have returned [`Poll::Ready`](../../../core/task/poll-enum/poll-enum.md), in which case the value contained in the [`Poll::Ready`](../../../core/task/poll-enum/poll-enum.md) variant is used as the result of the `await` expression itself.

r[expr.await.edition2018]

> [!EDITION-2018]
> Await expressions are only available beginning with Rust 2018.

## Task context

r[expr.await.task]

The task context refers to the [`Context`](../../../core/task/context-struct.md) which was supplied to the current [async context](block-expressions/async-blocks.md#async-context) when the async context itself was polled. Because `await` expressions are only legal in an async context, there must be some task context available.

## Approximate desugaring

r[expr.await.desugar]

Effectively, an await expression is roughly equivalent to the following non-normative desugaring:

```rust,ignore
match operand.into_future() {
    mut pinned => loop {
        let mut pin = unsafe { Pin::new_unchecked(&mut pinned) };
        match Pin::future::poll(Pin::borrow(&mut pin), &mut current_context) {
            Poll::Ready(r) => break r,
            Poll::Pending => yield Poll::Pending,
        }
    }
}
```

where the `yield` pseudo-code returns `Poll::Pending` and, when re-invoked, resumes execution from that point. The variable `current_context` refers to the context taken from the async environment.

Source: [`await-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/await-expr.html).
