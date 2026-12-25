# `async_fn_traits` library feature

See Also: [`fn_traits`](fn-traits-feature.md)

----

The `async_fn_traits` feature allows for implementation of the [`AsyncFn*`](../../core/ops/closure-traits/async-fn-trait.md) traits
for creating custom closure-like types that return futures.

The main difference to the `Fn*` family of traits is that `AsyncFn` can return a future
that borrows from itself (`FnOnce::Output` has no lifetime parameters, while `AsyncFnMut::CallRefFuture` does).

Source: [`async-fn-traits`](https://doc.rust-lang.org/1.100.1/unstable-book/library-features/async-fn-traits.html).
