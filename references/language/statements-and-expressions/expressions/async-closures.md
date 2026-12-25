# Async closures

r[expr.closure.async]

r[expr.closure.async.intro]
Closures marked with the `async` keyword indicate that they are asynchronous in an analogous way to an [async function](../../items/functions/async-functions.md).

r[expr.closure.async.future]
Calling the async closure does not perform any work, but instead evaluates to a value that implements [`Future`](../../../core/future/future-trait.md) that corresponds to the computation of the body of the closure.

```rust
async fn takes_async_callback(f: impl AsyncFn(u64)) {
    f(0).await;
    f(1).await;
}

async fn example() {
    takes_async_callback(async |i| {
        core::future::ready(i).await;
        println!("done with {i}.");
    }).await;
}
```

r[expr.closure.async.edition2018]

> [!EDITION-2018]
> Async closures are only available beginning with Rust 2018.

Source: [`closure-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/closure-expr.html#async-closures).
