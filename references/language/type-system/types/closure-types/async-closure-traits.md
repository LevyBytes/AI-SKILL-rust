# Async closure traits: `AsyncFn`, `AsyncFnMut` and `AsyncFnOnce`

r[type.closure.async.traits]

r[type.closure.async.traits.fn-family]
Async closures have a further restriction of whether or not they implement [`FnMut`](../../../../core/ops/closure-traits/fn-mut-trait.md) or [`Fn`](../../../../core/ops/closure-traits/fn-trait.md).

The [`Future`](../../../../core/future/future-trait.md) returned by the async closure has similar capturing characteristics as a closure. It captures place expressions from the async closure based on how they are used. The async closure is said to be *lending* to its [`Future`](../../../../core/future/future-trait.md) if it has either of the following properties:

- The `Future` includes a mutable capture.
- The async closure captures by value, except when the value is accessed with a dereference projection.

If the async closure is lending to its `Future`, then [`FnMut`](../../../../core/ops/closure-traits/fn-mut-trait.md) and [`Fn`](../../../../core/ops/closure-traits/fn-trait.md) are *not* implemented. [`FnOnce`](../../../../core/ops/closure-traits/fn-once-trait.md) is always implemented.

> **Example**: The first clause for a mutable capture can be illustrated with the following:
>
> ```rust,compile_fail
> fn takes_callback<Fut: Future>(c: impl FnMut() -> Fut) {}
>
> fn f() {
>     let mut x = 1i32;
>     let c = async || {
>         x = 2;  // x captured with MutBorrow
>     };
>     takes_callback(c);  // ERROR: async closure does not implement `FnMut`
> }
> ```
>
> The second clause for a regular value capture can be illustrated with the following:
>
> ```rust,compile_fail
> fn takes_callback<Fut: Future>(c: impl Fn() -> Fut) {}
>
> fn f() {
>     let x = &1i32;
>     let c = async move || {
>         let a = x + 2;  // x captured ByValue
>     };
>     takes_callback(c);  // ERROR: async closure does not implement `Fn`
> }
> ```
>
> The exception of the the second clause can be illustrated by using a dereference, which does allow `Fn` and `FnMut` to be implemented:
>
> ```rust
> fn takes_callback<Fut: Future>(c: impl Fn() -> Fut) {}
>
> fn f() {
>     let x = &1i32;
>     let c = async move || {
>         let a = *x + 2;
>     };
>     takes_callback(c);  // OK: implements `Fn`
> }
> ```

r[type.closure.async.traits.async-family]
Async closures implement [`AsyncFn`](../../../../core/ops/closure-traits/async-fn-trait.md), [`AsyncFnMut`](../../../../core/ops/closure-traits/async-fnmut-trait.md), and [`AsyncFnOnce`](../../../../core/ops/closure-traits/async-fnonce-trait.md) in an analogous way as regular closures implement [`Fn`](../../../../core/ops/closure-traits/fn-trait.md), [`FnMut`](../../../../core/ops/closure-traits/fn-mut-trait.md), and [`FnOnce`](../../../../core/ops/closure-traits/fn-once-trait.md); that is, depending on the use of the captured variables in its body.

Source: [`closure`](https://doc.rust-lang.org/1.100.1/reference/types/closure.html#async-closure-traits).
